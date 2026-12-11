# JUNGU/Qwen4-35B-A3B-Strata-Mac-ko

## Resumen

Qwen4-35B-A3B-Strata-Mac-ko es un paquete de despliegue autocontenido para macOS sobre Apple Silicon que empaqueta una version del modelo Qwen4-35B-A3B (arquitectura MoE de Alibaba Cloud) adaptada al motor Strata y con un ajuste especifico para corregir la generacion de caracteres Han y kana en respuestas en coreano. Lo publica el usuario JUNGU y no es un modelo entrenado desde cero, sino una integracion de tres piezas: el modelo base Qwen4-35B-A3B, el pack Compact de Strata y un LoRA de correccion multilingue (v2.0, sobre `lm_head`) de LPFchan fusionado en los pesos.

El objetivo practico es que un Mac con chip Apple Silicon y 32 GB de RAM pueda ejecutar localmente un MoE de gran tamano con decodificacion especulativa (MTP) activada y un rendimiento medido de unos 42 tok/s en un M2 Max. El paquete incluye solo los 7 ficheros que necesita el motor (pack Compact con el coreano corregido, tabla PLE-Q4, draft pack MTP y 4 ficheros de tokenizer), reduciendo la descarga a 21,79 GiB frente a los 33,32 GiB del instalador antiguo.

La relevancia actual esta en la distribucion: un instalador de una linea, verificacion SHA-256, conversion Metal local en unos 70 segundos y compatibilidad con clientes tipo Claude Code mediante una API local en `http://127.0.0.1:8080`. El modelo esta pensado para coreano e ingles; el resto de idiomas no esta declarado como soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), empaquetado para el motor Strata |
| Parametros totales | 20.480.395.008 (~20,5 mil millones, segun safetensors del repo) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 32K en las pruebas reportadas; opcion de instalacion `--context 64k` |
| Tipos de cuantizacion | Q4 (strata-q4-lite, tabla PLE-Q4); conversion Metal local a GGUF |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 (sujeta a los terminos del modelo base Qwen) |
| Formato de pesos | GGUF (Strata), con fichero `.strata` convertido a Metal GGUF en local |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de Alibaba Cloud. Sobre esa base, este paquete aplica dos capas de adaptacion: por un lado, el pack Compact y la tabla PLE-Q4 generados por strata-engine a partir de los pesos BF16 del modelo original; por otro, un LoRA de correccion multilingue (v2.0, aplicado sobre `lm_head`) de LPFchan, fusionado en los pesos para reducir la aparicion de caracteres Han y kana en respuestas coreanas. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica destacable no esta en el entrenamiento sino en el runtime: el motor Strata incorpora decodificacion especulativa mediante un draft pack MTP (multi-token prediction), que en las pruebas del autor eleva la velocidad a 41,7 tok/s de media (rango 38,2-45,0 tok/s) en un M2 Max de 32 GB. La conversion a Metal GGUF se realiza localmente durante la instalacion (unos 68-70 segundos) en lugar de distribuir los binarios ya convertidos, lo que reduce el tamano de descarga.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles, con correccion especifica de la mezcla de silabarios (Han/kana) en salida coreana.
- Modo thinking configurable (desactivado en las pruebas de rendimiento reportadas).
- Decodificacion especulativa MTP para acelerar la generacion token a token.
- Servidor HTTP local compatible con la API de Anthropic, lo que permite conectarlo a clientes como Claude Code.
- Cache de conversacion configurable (`--conversation-cache-mib`).
- Perfil de runtime gestionable (`strata runtime start/stop --profile qwen4-ko`).
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada (el paquete excluye explicitamente el Vision pack).

## Casos de uso

- Asistente de codigo local en Mac: el servidor expone la API en `http://127.0.0.1:8080` con el identificador `qwen4-35b-a3b-compact`, de modo que se puede apuntar `ANTHROPIC_BASE_URL` a el y usar Claude Code sin salida a internet.
- Procesamiento de texto en coreano en estaciones de trabajo Apple Silicon: el ajuste reduce la tasa de respuestas con caracteres Han/kana del 82,0% al 5,0% en 100 prompts coreanos, lo que lo hace apto para redaccion y resumen en ese idioma.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local sobre Metal, los datos no salen del equipo, adecuado para documentos internos.
- Prototipado rapido de aplicaciones LLM: la instalacion de una linea y el arranque en unos 2 minutos 44 segundos (excluyendo descarga) permiten tener un endpoint funcional en un portatil.
- Traduccion y asistencia bilingue coreano-ingles: el modelo declara ambos idiomas y el LoRA corrige la fuga de caracteres de otros silabarios.
- Experimentacion con decodificacion especulativa: el draft pack MTP incluido permite medir el impacto del speculative decoding en hardware consumer Apple.
- Evaluacion de modelos MoE de ~20B en hardware de consumo: sirve como banco de pruebas para comparar latencia y calidad frente a alternativas cuantizadas.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M2 Max 32 GB (Metal, contexto 32K, thinking off, MTP on, 100 prompts coreanos):

| Metrica | Compact original | Este paquete |
|---|---:|---:|
| Respuestas con Han/kana | 82,0% (82/100) | 5,0% (5/100) |
| Han/kana por 1.000 caracteres | 24,96 | 0,15 (kana 0) |
| Velocidad de decodificacion (media de 3 ejecuciones) | 42,25 tok/s | 42,36 tok/s |
| Time to first token (media de 3 ejecuciones) | 0,671 s | 0,670 s |
| MTP drafts aceptados (5 prompts) | on | on (38,2-45,0 tok/s, media 41,7) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: 32 GB recomendados en Apple Silicon; el instalador avisa por debajo de 32 GB y no se ha probado en esa configuracion.
- CPU: Apple Silicon (arm64) exclusivamente; Intel Mac no soportado.
- Sistema operativo: macOS 15 o superior (probado en macOS 26.5.1).
- Disco: ~27,1 GiB tras la conversion Metal; descarga de 21,79 GiB (23,40 GB).
- GPU: no aplica GPU dedicada; se ejecuta sobre Metal en el SoC Apple (probado en M2 Max).
- Despliegue: motor Strata (`0.2.28` con `strata-q4-lite 0.1.75.1-macos-arm64-metal`), instalacion via `install.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 42,36 tok/s de decodificacion, 0,670 s de time to first token, 38,2-45,0 tok/s con MTP en 5 prompts.
- Tiempos de instalacion: 38 min 48 s en limpio (36 min 10 s de descarga a ~10,3 MB/s), 2 min 44 s de setup local, 35 s en reejecucion con 0 B descargados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata-Mac-ko (este) | ~20,5B (MoE) | 32K (hasta 64K) | ko, en | Apache-2.0 | HF, instalador macOS |
| Qwen/Qwen4-35B-A3B (base) | ~20,5B (MoE) | no disponible | no disponible | Apache-2.0 | HF |
| strata-engine/Qwen4-35B-A3B-Strata | no disponible | no disponible | no disponible | Apache-2.0 | HF |
| JUNGU/Qwen4-35B-A3B-Strata-Compact-ko | no disponible | no disponible | ko, en | Apache-2.0 | HF (Linux/Windows) |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta limitado a macOS 15+ sobre Apple Silicon; no funciona en Intel Mac, Linux ni Windows (para esos casos el autor remite a otro repositorio).
- Solo declara soporte de coreano e ingles; el comportamiento en otros idiomas no esta garantizado.
- Aunque el ajuste reduce la fuga de caracteres Han/kana al 5,0% de respuestas, no la elimina por completo.
- Excluye el Vision pack, por lo que no hay capacidades multimodales en este bundle.
- El fichero convertido `~/.local/share/strata-ko/qwen4-35b-a3b-compact/Qwen4-35B-A3B-Compact-ko.strata` no debe moverse ni borrarse: el GGUF Metal almacena su ruta absoluta.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- La licencia Apache-2.0 esta sujeta a los terminos del modelo base Qwen; conviene revisar la model card de Qwen antes de uso comercial.
- El rendimiento reportado (42 tok/s) corresponde a un M2 Max de 32 GB; en equipos con menos RAM o generaciones anteriores puede degradarse o no ser viable.
- Solo 99 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Mac-ko
- Repositorio para Linux/Windows: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Compact-ko
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Motor Strata: https://github.com/Niko1221/Strata
- GGUF alternativo del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Informe de resultados: https://huggingface.co/JUNGU/Qwen4-35B-A3B-Strata-Compact-ko
