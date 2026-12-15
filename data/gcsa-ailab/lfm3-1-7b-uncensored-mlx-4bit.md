# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit

## Resumen

LFM3-1.7B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX de Apple del modelo LiquidAI/LFM3-1.7B, publicado por GCSA-AiLab. Se trata de una variante "abliterada" (modificada para reducir el comportamiento de rechazo) y empaquetada en formato MLX para ejecucion en hardware Apple Silicon. El modelo base pertenece a la familia LFM3 de LiquidAI, orientada a despliegue en el borde (edge deployment).

El repositorio contiene unicamente la release 4bit en MLX, con un unico archivo de pesos de aproximadamente 0,923 GiB. El modelo esta pensado para generacion de texto conversacional en chino e ingles, y su licencia es la LFM Open License v1.0.

Su relevancia radica en ofrecer una opcion ligera y ejecutable en dispositivos Apple para experimentacion con modelos de 1,7B de parametros sin las restricciones de rechazo del modelo original, aunque con las advertencias de seguridad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de LiquidAI; detalles de arquitectura no especificados en la informacion) |
| Parametros totales | 1,7B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | LFM Open License v1.0 (other) |
| Formato de pesos | MLX, safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-1.7B ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El modelo derivado ha sido modificado mediante tecnicas de "abliteration" (etiqueta abliterix) para reducir el comportamiento de rechazo, y posteriormente cuantizado a 4 bits para MLX.

La model card indica que la evaluacion de origen cubre el modelo BF16 original, no esta exportacion cuantizada, por lo que el rendimiento de la version 4bit debe verificarse en las tareas propias del usuario. El runtime requiere soporte explicito de LFM3.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Comportamiento de rechazo reducido (variante "uncensored"), lo que amplia el rango de respuestas generadas.
- Despliegue en el borde (edge-deployment) sobre hardware Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Experimentacion local en Mac: ejecutar un modelo de 1,7B en 4 bits con MLX permite probar generacion de texto en un portatil Apple sin GPU dedicada, gracias a los aproximadamente 0,923 GiB de pesos.
- Prototipado de chatbots conversacionales en chino e ingles: el modelo puede gestionar turnos conversacionales basicos en entornos de desarrollo antes de migrar a modelos mayores.
- Investigacion sobre abliteration y seguridad: util para estudiar como la modificacion del comportamiento de rechazo afecta a la calidad y seguridad de las respuestas.
- Generacion de texto creativo sin filtros restrictivos: escenarios donde se requiere explorar respuestas no censuradas, con revision humana obligatoria.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantizacion 4bit MLX frente al modelo BF16 original.
- Aplicaciones offline en dispositivos Apple: integracion en herramientas locales que requieren inferencia sin conexion y con requisitos de memoria reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan aproximadamente 0,923 GiB en disco; la memoria en tiempo de ejecucion es adicional y no se especifica.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M); no se detallan modelos concretos.
- Cabe en equipos consumer Apple con memoria unificada suficiente para cargar el modelo y el runtime.
- Opciones de despliegue: MLX (libreria mlx); se requiere un runtime de texto con soporte explicito de LFM3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX-4bit | 1,7B (sin verificar) | no disponible | MLX 4bit | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | BF16 (original) | LFM Open License v1.0 | Hugging Face |
| GCSA-AiLab/LFM3-1.7B-Uncensored-MLX | 1,7B (sin verificar) | no disponible | MLX (sin cuantizar) | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo puede debilitar las salvaguardas; la model card advierte de revisar la calidad y seguridad de las salidas.
- Riesgo de alucinacion inherente a modelos de 1,7B; no se han publicado evaluaciones de fiabilidad.
- Solo se documentan chino e ingles; el rendimiento en castellano no esta verificado.
- La licencia LFM Open License v1.0 impone condiciones especificas; deben revisarse antes de uso comercial y conservarse los avisos de licencia y atribucion al redistribuir.
- La evaluacion de origen corresponde al modelo BF16, no a esta cuantizacion 4bit; el rendimiento real puede degradarse.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Requiere un runtime con soporte explicito de LFM3; una descarga correcta no garantiza que el backend pueda ejecutar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Version sin cuantizar MLX: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/blob/f1801f213782caa8fd0e127f943ed496375fc3d3/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX/tree/f1801f213782caa8fd0e127f943ed496375fc3d3
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit/blob/main/LICENSE
