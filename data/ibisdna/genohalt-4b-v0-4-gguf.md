# IbisDNA/genohalt-4b-v0.4-GGUF

## Resumen

GenoHalt 4B v0.4 es un modelo especializado en la verificacion de afirmaciones de asociacion de variantes genomicas individuales extraidas de articulos cientificos en ingles. Desarrollado por Eric R. W. Lindquist en Ibis Genomic Analytics LLC, el modelo recibe un paquete de evidencia bibliografica y emite un veredicto sobre si la evidencia respalda la afirmacion, la contradice, la deja sin resolver o presenta un defecto que impide emitir juicio.

Se trata de un fine-tuning con LoRA sobre Qwen3.5-4B (4.326.350.848 parametros en BF16), en el que se aplico primero un ajuste supervisado con 900 ejemplos durante dos epocas y despues optimizacion de politicas mediante GRPO (group relative policy optimization) con recompensas deterministas sobre 1.530 items de entrenamiento. La version publicada en este repositorio esta cuantizada en GGUF (Q6_K y Q8_0).

Su relevancia radica en que demuestra que un modelo de 4B especializado, combinado con un sistema de compuertas deterministas, supera ampliamente a baselines generalistas mucho mas grandes (93,00 % frente a 63,33 % de Qwen3.5-27B) en una tarea verificable y acotada, con un coste de inferencia muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-4B (combina atencion lineal y atencion completa segun la model card) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens en la configuracion de ejemplo (`-c 8192`) |
| Tipos de cuantizacion | Q6_K (3.563.032.896 bytes) y Q8_0 (4.610.584.896 bytes) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (los adaptadores originales, no incluidos aqui, son safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B en BF16 y se adapta mediante LoRA de texto dirigido a las proyecciones de atencion lineal, atencion completa y feed-forward. El primer adaptador se entreno con ajuste supervisado sobre 900 ejemplos durante dos epocas (`sft-epoch-2`). Sobre el modelo fusionado se aplico un segundo adaptador entrenado con GRPO con recompensas deterministas sobre 1.530 items, seleccionando el paso 150 tras validar con 150 items apartados.

Los dos ficheros GGUF publicados contienen el modelo fusionado y funcionan sin necesidad de los adaptadores. Para reconstruir el modelo en BF16 es necesario aplicar ambos adaptadores en orden: primero `sft-epoch-2` sobre Qwen3.5-4B y despues `grpo-s150` usando como base el modelo ya fusionado (aplicar solo el segundo omitiria el entrenamiento supervisado).

La innovacion principal no esta en el modelo en si, sino en el protocolo de evaluacion: el CLI de GenoHalt verifica la evidencia mediante compuertas deterministas, serializa solo los campos visibles al modelo y llama al modelo unicamente para los items no resueltos. Los items resueltos sin inferencia contribuyen cero tokens.

## Capacidades

- Verificacion de afirmaciones de asociacion de variantes genomicas en articulos de investigacion en ingles, con cuatro clases de salida: respaldada, contradicha, sin resolver o defectuosa.
- Razonamiento con modo de razonamiento activado mediante etiquetas think y `--reasoning-format deepseek` en llama-server.
- Generacion de texto conversational en ingles.
- Integracion con el CLI y las compuertas deterministas del proyecto GenoHalt para auditorias sin conexion.
- Deteccion de defectos de diseno en cinco clases deterministas.
- Tool calling y function calling: no disponible.
- Capacidades multilingues: no disponible; solo en.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Auditoria sistematica de literatura genomica: el CLI procesa lotes de paquetes de evidencia (`val_v0.4.jsonl`) en modo offline y llama al modelo solo para los items no resueltos por las compuertas, reduciendo el coste computacional de revisiones bibliograficas a gran escala.
- Revision de manuscritos en fase de prepublicacion: el modelo emite un veredicto sobre si la evidencia presentada respalda una afirmacion de asociacion de una variante individual, con la advertencia de revisar explicitamente los alelos de efecto y de referencia antes de aceptar veredictos direccionales.
- Deteccion de defectos de diseno experimental: las cinco clases deterministas permiten marcar articulos que mezclan brazos de intervencion y placebo, combinan mediciones de suero y plasma, atribuyen una puntuacion de cuatro variantes a una sola o seleccionan participantes por respuesta postratamiento sin ajuste.
- Extraccion y curacion de bases de datos de asociaciones geneticas: el modelo sirve como verificador previo a la incorporacion de afirmaciones a un catalogo interno, filtrando casos contradichos o sin resolver.
- Despliegue en entornos con recursos limitados: con 3,56 GB en Q6_K, puede ejecutarse en una GPU de consumo o incluso en CPU mediante llama-server, adecuado para grupos de investigacion sin acceso a clústeres.
- Evaluacion comparativa interna: los paquetes de validacion y test del repositorio permiten reproducir el protocolo (300 items, 59 articulos) y comparar configuraciones de cuantizacion o modelos base.

## Benchmarks y rendimiento

Resultados del test set (300 afirmaciones de 59 articulos, temperatura 0, cuatro clases):

| Sistema | Exactitud | Macro-F1 | Correctos de 200 | Tokens por item |
|---|---:|---:|---:|---:|
| GenoHalt Q6_K con compuertas | 93,00 % | 0,9133 | 179/200 | 193,4 |
| GenoHalt Q8_0 con compuertas | 93,00 % | 0,9131 | 179/200 | 196,2 |
| GenoHalt BF16 con compuertas | 93,33 % | 0,9165 | 180/200 | 195,7 |
| GenoHalt Q6_K sin compuertas | 75,00 % | 0,7547 | 176/200 | 286,1 |
| Qwen3.5-27B con compuertas | 63,33 % | 0,6089 | 93/200 | 332,6 |
| Qwen3.5-4B con compuertas | 44,67 % | 0,3802 | 37/200 | 354,6 |

Q6_K y Q8_0 devolvieron 279 veredictos hibridos correctos; BF16 devolvio 280. Las comparaciones emparejadas frente a BF16 dieron un valor p exacto de McNemar de 1,000. El estudio no especifico margen de equivalencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB para Q6_K y 4,6 GB para Q8_0, mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas; las configuraciones de referencia usan `-ngl 99` para descargar todas las capas a GPU.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores, y parcialmente en GPUs de 4 GB con descarga parcial de capas a CPU.
- Opciones de despliegue: llama-server (documentado en la model card) y, por formato, llama.cpp, Ollama y cualquier runtime compatible con GGUF; el uso de compuertas y CLI requiere el proyecto GenoHalt.
- Latencia y throughput: no disponible; solo se conoce el consumo medio de 193,4 tokens por item en Q6_K con compuertas.
- Contexto de ejecucion recomendado: `-c 8192 -np 1`, con `--jinja --reasoning-format deepseek` y limite de 768 tokens de razonamiento en la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud en la tarea | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| GenoHalt 4B v0.4 (Q6_K) | 4,33B | 8192 | 93,00 % | apache-2.0 | GGUF en Hugging Face y adaptadores LoRA |
| Qwen3.5-4B (base) | 4,33B aprox. | no disponible | 44,67 % | no disponible | Hugging Face |
| Qwen3.5-27B (base) | no disponible | no disponible | 63,33 % | no disponible | Hugging Face |

No se dispone de datos comparativos de otros modelos especializados en verificacion genomica.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: no usar para interpretacion clinica, diagnostico ni tratamiento, y no introducir datos de pacientes en la entrada.
- Riesgo de error direccional: el hibrido Q6_K invirtio 19 de 120 afirmaciones direccionales; hay que comprobar el alelo de efecto y el alelo de referencia antes de aceptar un veredicto direccional.
- Sobre los 180 items restantes emite un unico veredicto direccional, que constituye una categoria de error distinta a la inversion.
- El conjunto de test incluye 20 ejemplos sinteticos de diseno confundido (cinco por escenario) y solo un anotador humano evaluo la concordancia con el pipeline de etiquetado.
- Hace falta mas evidencia para otros disenos de estudio, otros idiomas y afirmaciones sobre multiples variantes.
- El modelo solo adiestra y evalua en ingles.
- La auditoria offline puede diferir de la evaluacion publicada si faltan registros de referencia en la cache local.
- Al aplicar el adaptador GRPO directamente sobre el checkpoint original de Qwen se omite el entrenamiento supervisado.
- La licencia apache-2.0 permite uso comercial, pero la propia model card restringe el uso del modelo a investigacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IbisDNA/genohalt-4b-v0.4-GGUF
- Archivos GGUF: https://huggingface.co/IbisDNA/genohalt-4b-v0.4-GGUF/tree/main
- Adaptadores LoRA: https://huggingface.co/IbisDNA/genohalt-4b-v0.4/tree/main
- Codigo y ejemplos: https://github.com/IbisDNA/genohalt
- Codigo de entrenamiento: https://github.com/IbisDNA/genohalt/tree/main/src/genohalt/train
- Protocolo de evaluacion: https://github.com/IbisDNA/genohalt/blob/main/docs/gold-preregistration-v0.4.md
- Lanzador de evaluacion: https://github.com/IbisDNA/genohalt/blob/main/scripts/run_m4_leg1_vllm.sh
- Resumen de evaluacion: https://github.com/IbisDNA/genohalt/blob/main/data/manifests/v0.4-gold-summary.json
- Estadisticas emparejadas: https://github.com/IbisDNA/genohalt/blob/main/data/manifests/v0.4-gold-stats.json
- Registro de licencias: https://github.com/IbisDNA/genohalt/blob/main/data/manifests/v0.4-license-ledger.csv
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
