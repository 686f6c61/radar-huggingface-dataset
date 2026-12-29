# Lucasgitguy-co/LvW-Ming-TTS-0.5B-web

## Resumen
LvW-Ming-TTS-0.5B-web es una version cuantizada y compilada para WebAssembly del modelo de sintesis de voz LvW-Ming-TTS-0.5B, desarrollado por el usuario Lucasgitguy-co con el runtime fusor-ai y el proyecto ming-wasm. El modelo se distribuye como un bundle que permite ejecutar conversion de texto a voz (TTS) directamente en la CPU del navegador, sin enviar datos a servidores externos. Con 0,5B parametros y un perfil de cuantizacion mixto (4 bits en capas LLM y decodificador VAE, 7 bits en flow head, agregador y embeddings), ocupa un repositorio de 0,9 GB.

El autor publica esta variante con la puerta de liberacion en estado de fallo: el fine-tune no supera al modelo base en el conjunto de prueba reservado (error medio del 7,11 % frente al 6,99 % del base, fallos de parada 3/420 frente a 2/420, y degradacion adicional en espanol). Por tanto, es relevante como objeto de inspeccion y experimentacion en entornos web on-device, no como opcion recomendada para produccion, donde el modelo base es la alternativa segura.

Admite texto en chino, ingles, aleman, espanol, frances, coreano y japones, y dispone de licencia MIT. No es un checkpoint PyTorch ni safetensors: solo carga en el runtime ming-wasm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de red; bundle con capas LLM, decodificador VAE, flow head, agregador y embeddings compilados para WebAssembly |
| Parametros totales | 0,5B (segun nombre del modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Perfil mixto: 4 bits en capas LLM y decodificador VAE; 7 bits en flow head, agregador y embeddings |
| Idiomas soportados | zh, en, de, es, fr, ko, ja |
| Licencia | MIT |
| Formato de pesos | Bundle fusor-ai formato 1 (no es safetensors ni GGUF); manifest.json con hashes BLAKE3 |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base LvW-Ming-TTS-0.5B, salvo que se trata de un sistema de sintesis de voz que incorpora un truncamiento de tipo LLM, un decodificador VAE, una flow head, un agregador y embeddings. Esta version web se obtiene compilando el checkpoint con la CLI `ming compile` de ming-wasm (commit 7252aa5, fusor-ai 0.1.2) en perfil `mix`, lo que genera un bundle en formato 1 legible por el runtime WebAssembly.

El modelo aparece como un fine-tune del base LvW-Ming-TTS-0.5B, pero la puerta de liberacion fallo: en el conjunto de prueba reservado su error medio fue del 7,11 % frente al 6,99 % del base, con 3/420 fallos de parada frente a 2/420, y empeoramiento en espanol. La comprobacion de formato tambien fallo: 30 frases reservadas en en/zh dieron un error medio del 8,23 % frente al 6,91 % del modelo PyTorch con el mismo codigo de runtime. No se dispone de datos sobre corpus de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Sintesis de voz (text-to-speech) multiidioma en zh, en, de, es, fr, ko y ja.
- Ejecucion on-device dentro del navegador mediante WebAssembly, sin que el texto salga de la pagina.
- Clonacion de voz y voces integradas (heredadas del modelo base, restringidas a investigacion y uso creativo legitimo).
- Carga de bundle con integridad verificable: manifest.json con hashes BLAKE3 por tensor y por parte.
- Compatibilidad con el runtime ming-wasm de fusor-ai; el formato 1 solo lo leen versiones con fusor-ai 0.1.2 y anteriores.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso
- Demostraciones web interactivas de TTS: desplegando el bundle en una pagina con ming-wasm, el usuario puede introducir texto y escuchar la sintesis sin backend ni transferencia de datos.
- Prototipos de accesibilidad en el navegador: lectura en voz alta de contenido generado en cliente para personas con discapacidad visual, aprovechando la ejecucion local.
- Pruebas de privacidad en sintesis de voz: escenarios donde el texto (por ejemplo, notas medicas o datos sensibles) no debe abandonar el dispositivo; al ejecutarse en WASM sobre la CPU del cliente se elimina el envio a servidores.
- Evaluacion de cuantizacion mixta: comparar el error medio del bundle (8,23 % en 30 frases en/zh) con el checkpoint PyTorch (6,91 %) para estudiar el impacto de los 4/7 bits en la calidad de la voz.
- Generacion de voz en aplicaciones offline o edge con requisitos legales de soberania del dato: el modelo corre en el cliente, sin dependencia de servicios en la nube.
- Inspeccion de resultados de fine-tuning fallido: util como caso de estudio reproducible de una liberacion que no supero las reglas de rendimiento predefinidas (error medio, fallos de parada y degradacion por idioma).
- Experimentos con voces clonadas en investigacion de habla: el modelo hereda la funcionalidad de clonacion para pruebas academicas bajo las restricciones de uso responsable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que la tarea es de synthesis de voz. Los unicos datos cuantitativos son las metricas de la puerta de liberacion:

| Metrica | Base | Este modelo | Resultado |
|---|---|---|---|
| Error medio en test reservado | 6,99 % | 7,11 % | FAIL |
| Fallos de parada | 2/420 | 3/420 | FAIL |
| Degradacion por idioma | — | es peor | FAIL |
| Error medio en 30 frases en/zh (ming say) | 6,91 % (PyTorch) | 8,23 % | FAIL |

## Requisitos de hardware
- VRAM: no aplica en el navegador; la inferencia se ejecuta en CPU mediante WebAssembly. El bundle ocupa 0,9 GB de disco o descarga.
- GPU: no se requiere GPU; no se documentan aceleraciones por WebGPU ni GPU especificas.
- Consumidor: puede ejecutarse en cualquier equipo con navegador moderno que soporte WebAssembly, incluido hardware de consumidor modesto; no se dan cifras de memoria RAM.
- Despliegue: runtime ming-wasm (fusionado con fusor-ai 0.1.2 para formato 1), pagina publica ming-wasm.fusor.build; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la CPU del cliente y no se han publicado mediciones.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LvW-Ming-TTS-0.5B-web | 0,5B | no disponible | bundle fusor-ai (WASM) | MIT | Fine-tune con puerta de liberacion fallida |
| LvW-Ming-TTS-0.5B (base) | 0,5B | no disponible | no disponible (checkpoint original) | no disponible | Mejor rendimiento que este fine-tune en test |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo no supera al base: error medio 7,11 % frente a 6,99 %, mas fallos de parada (3/420 frente a 2/420) y degradacion en espanol; no se recomienda para uso real.
- La comprobacion de formato tambien falla: error medio del 8,23 % en 30 frases en/zh frente al 6,91 % del modelo PyTorch.
- Solo carga en el runtime ming-wasm; no es un checkpoint PyTorch ni safetensors, lo que impide su uso en pipelines estandar de inferencia.
- El bundle usa formato 1, que las versiones de ming-wasm con fusor-ai 0.1.3 o posterior ya no leen; si se autoaloja un runtime nuevo hay que recompilar con `ming compile <checkpoint> <out> --profile mix`.
- Riesgo de uso indebido asociado a la clonacion de voz: no suplantar personas reales sin consentimiento, no enganar ni infringir la ley; etiquetar el habla sintetica cuando pueda confundirse con una grabacion real.
- No se han publicado datos de sesgos, robustez en entradas largas ni latencia en produccion.
- La licencia MIT permite uso comercial, pero las restricciones de uso responsable de la sintesis de voz y la clonacion siguen vigentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-web
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B
- Runtime ming-wasm: https://github.com/fusor-rs/ming-wasm
- Proyecto fusor-ai: https://github.com/fusor-rs/fusor-ai
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Demo en el navegador: https://ming-wasm.fusor.build/?model=https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-web/resolve/main/
- Ficheros de calibracion y entrenamiento: `calibration/README.md` y `training/` dentro del repositorio del modelo
