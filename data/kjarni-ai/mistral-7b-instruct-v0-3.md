# kjarni-ai/Mistral-7B-Instruct-v0.3

## Resumen

Mistral-7B-Instruct-v0.3 es un modelo de lenguaje de 7.248 millones de parametros desarrollado originalmente por Mistral AI en 2024. Se trata de la version 0.3 de su modelo instruct de 7B, que amplia el vocabulario a 32.768 tokens y anade soporte nativo de function calling. Esta ficha concreta corresponde al repositorio `kjarni-ai/Mistral-7B-Instruct-v0.3`, un rehosting sin modificaciones de los pesos originales, publicado por kjarni-ai para su uso con la libreria nativa Kjarni, que permite ejecutar el modelo localmente sin runtime de Python, servidor ni servicio en la nube.

El modelo resuelve tareas de generacion de texto conversacional, razonamiento e instruccion general, con una ventana de contexto de 32.768 tokens. Es relevante porque combina un tamano manejable (7B) con licencia Apache 2.0, lo que facilita su despliegue en produccion y su integracion en entornos con requisitos estrictos de privacidad o sin conectividad. La arquitectura es un transformer decoder-only denso, sin mezcla de expertos.

El repositorio incluye tanto los pesos completos en safetensors (identicos byte a byte a los de Mistral AI en la revision `c170c708c41dac9275d15a8fff4eca08d52bab71`) como una cuantizacion Q4_K_M en GGUF de bartowski, copiada sin cambios. El modelo descarga los pesos en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF, de bartowski); pesos completos en safetensors |
| Idiomas soportados | Principalmente ingles (no se detalla lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (completo), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

Mistral-7B-Instruct-v0.3 es un transformer decoder-only denso de 7.248 millones de parametros, sucesor de la familia Mistral 7B. La version 0.3 introduce dos cambios principales respecto a versiones anteriores: la ampliacion del vocabulario a 32.768 tokens y el soporte de function calling. La ventana de contexto es de 32.768 tokens.

Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada; la model card remite a la model card original de Mistral AI. Este repositorio de kjarni-ai no modifica el modelo: los pesos, configuracion y tokenizer son identicos a los originales. La unica diferencia es que se omiten `consolidated.safetensors` y `params.json`, y se sustituye la model card. La cuantizacion Q4_K_M procede de bartowski y se incluye sin alteraciones.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento e instruccion general.
- Soporte de function calling / tool calling (introducido en la version 0.3).
- Capacidad multilingue limitada, con mejor rendimiento en ingles.
- Integracion con la libreria Kjarni en multiples lenguajes: linea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- Ejecucion local sin runtime de Python, servidor ni servicio en la nube.
- Posibilidad de ejecucion en GPU o en CPU con pesos de 4 bits.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, adecuado para aplicaciones de escritorio o entornos sin conectividad donde la privacidad es critica.
- Integracion en aplicaciones nativas: mediante la libreria Kjarni se puede incrustar el modelo en aplicaciones Rust, C#, C++ o Go sin depender de Python, lo que simplifica el despliegue en productos de escritorio.
- Tool calling en pipelines automatizados: el soporte de function calling permite al modelo invocar herramientas externas, util para orquestar tareas como consultas a APIs o ejecucion de comandos.
- Prototipado rapido en CPU: con los pesos Q4_K_M (4,4 GB) el modelo puede ejecutarse en equipos sin GPU dedicada, lo que facilita pruebas y desarrollo en portatiles.
- Generacion de texto y resumenes: tareas de redaccion asistida, resumen de documentos y transformacion de texto en ingles, aprovechando la ventana de contexto extendida.
- Educacion y experimentacion: al ser un modelo de 7B con licencia Apache 2.0 y pesos abiertos, es adecuado para investigacion, fine-tuning y experimentacion academica.
- Atencion al cliente en local: despliegue en infraestructura propia para gestionar consultas con contexto largo sin enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,5 GB para pesos completos en FP16; aproximadamente 4,4 GB para la cuantizacion Q4_K_M.
- GPU recomendadas: no se especifican modelos concretos en la informacion. Por tamano, una GPU con 16 GB o mas (por ejemplo, RTX 4090, A100) puede alojar los pesos completos; una GPU con 6-8 GB puede alojar la cuantizacion Q4_K_M.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M en GPUs con al menos 6 GB de VRAM; los pesos completos requieren GPUs de gama alta con 16 GB o mas.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go); soporte de GPU mediante `--gpu` o `device="gpu"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3 (kjarni-ai) | 7.248 M | 32.768 | Apache 2.0 | Hugging Face, Kjarni |
| Mistral-7B-Instruct-v0.3 (original) | 7.248 M | 32.768 | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.2 | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La diferencia principal entre este repositorio y el original de Mistral AI es el empaquetado para Kjarni y la inclusion de la cuantizacion Q4_K_M; los pesos son identicos.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion; la model card remite a la original de Mistral AI.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no se cuantifica en la informacion.
- Limitaciones de contexto o idioma: el modelo funciona mejor en ingles; el soporte de otros idiomas es limitado. La ventana de contexto es de 32.768 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. Kjarni y este hosting no estan afiliados ni respaldados por Mistral AI.
- Caveats para produccion: la cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos completos; el rendimiento en CPU es inferior al de GPU. El modelo es de 2024 y puede quedar por detras de alternativas mas recientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Mistral-7B-Instruct-v0.3
- Modelo original: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Cuantizacion de bartowski: https://huggingface.co/bartowski/Mistral-7B-Instruct-v0.3-GGUF
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Instalacion de Kjarni: https://github.com/kjarni-ai/kjarni#install
