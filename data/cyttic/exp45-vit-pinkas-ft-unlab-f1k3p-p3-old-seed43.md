# cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-seed43

## Resumen
`exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-seed43` es un modelo de reconocimiento optico de caracteres manuscritos (HTR) basado en Vision Transformer con salida CTC, desarrollado por `cyttic`. Se trata de un ajuste fino sobre el checkpoint previo `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3` y esta especializado en la lectura de lineas manuscritas del dataset Pinkas, un corpus historico de registros de la comunidad judia centroeuropea del siglo XIX.

El modelo se enmarca en el proyecto experimental "Pinkas pilot" (exp42) y corresponde a la ejecucion `ft_unlab-f1k3p_P3_old_s43`, entrenada con 83 lineas reales de 3 paginas adaptadas y aumentado de datos activado (rotacion A1, fold 1). Es relevante porque aborda un dominio muy concreto y de baja disponibilidad de anotaciones: transcripcion automatica de documentos manuscritos historicos, donde los modelos genericos fallan por la cursiva, la grafia y el deterioro del soporte.

En el conjunto de desarrollo (3 paginas, 108 lineas, con contraste estirado y decodificacion voraz) obtiene CER 0.3318 y WER 0.8518. Los resultados deben interpretarse con cautela dado el reducido tamano de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con cabecera CTC para reconocimiento de lineas de texto manuscrito |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo procesa imagenes de linea, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (manuscrito historico del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea un backbone Vision Transformer que codifica la imagen de una linea manuscrita y una cabecera CTC que decodifica la secuencia de caracteres sin necesidad de segmentacion previa por caracter o palabra. Es un ajuste fino (finetune) del checkpoint previo `exp45-vit-pinkas-pre-unlab-f1k3p-p3`, con semilla 43.

El entrenamiento se realizo sobre 83 lineas reales del dataset Pinkas extraidas de 3 paginas, con aumento de datos configurado en `exp42_pinkas/pinkas_augment.py` (rotacion A1, fold 1). Las paginas retenidas para evaluacion son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se documentan detalles sobre el numero total de tokens de entrenamiento, composicion completa del dataset ni uso de RLHF o DPO (etiquetas think no mencionadas en la informacion disponible).

## Capacidades
- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre imagenes, mediante decodificacion CTC.
- Especializacion en manuscritos del dataset Pinkas (registros de la comunidad judia centroeuropea, escritura bindescript/cursiva).
- Transcripcion end-to-end sin segmentacion manual de palabras o caracteres.
- Robustez parcial ante variaciones de rotacion gracias al aumento A1 rotacion fold 1.
- Decodificacion voraz (greedy) como metodo de referencia en la evaluacion publicada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues explicitas: no disponibles.
- Modo thinking, vision general o audio: no disponibles (la vision se limita a lectura de lineas).

## Casos de uso
- Digitalizacion de registros historicos: transcripcion automatica de lineas manuscritas de libros de la comunidad (Pinkas) para construir corpus indexables, aprovechando el modelo CTE sobre imagenes de linea.
- Investigacion historica y genealogica: procesamiento de paginas escaneadas de archivos comunitarios para buscar nombres, fechas y eventos sin transcripcion manual linea a linea.
- Preservacion cultural en bibliotecas y archivos: pipeline de HTR para fondos manuscritos del siglo XIX, con revision humana posterior dada la tasa de error actual.
- Generacion de datos de entrenamiento: uso del modelo como etiquetador debil sobre paginas no anotadas para ampliar corpus antes de un nuevo ajuste.
- Evaluacion de tecnicas de aumento: el modelo sirve como punto de comparacion (seed 43, rotacion fold 1) frente a otras semillas y configuraciones del mismo experimento.
- Analisis cuantitativo de calidad HTR: extraccion de CER/WER por pagina para priorizar que paginas requieren revision humana o reentrenamiento.
- Integracion en visores de archivo: transcripcion bajo demanda de lineas recortadas por el usuario en una interfaz de consulta documental.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas) | 0.3318 |
| WER | Dev (3 paginas, 108 lineas) | 0.8518 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: al tratarse de 88.496.664 parametros, en FP32 los pesos ocupan ~354 MB; en FP16/BF16 ~177 MB. El pico real depende de la resolucion de la imagen de linea y del tamano del lote, pero es probablemente inferior a 1-2 GB en FP16.
- GPU recomendadas: cualquier GPU moderna con capacidad para ViT; RTX 3060/4070/4090, A100, H100 son suficientes y en la mayoria de casos sobredimensionadas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer con >= 4 GB de VRAM (preliminar, no documentado).
- Opciones de despliegue: PyTorch / Hugging Face Transformers (pesos safetensors). vLLM, llama.cpp, Ollama y TGI no son aplicables al no ser un modelo de lenguaje; no disponible soporte de ONNX o TensorRT en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-seed43` | 88,5 M | HTR linea (Pinkas) | MIT | Publico en Hugging Face |
| `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3` | no disponible | Preentrenamiento HTR (Pinkas) | no disponible | Publico en Hugging Face (checkpoint base) |
| Kraken / Calamari / PyLaia | no disponible | HTR generico | varian (mayoria abiertas) | Modelos publicos, no especificos de Pinkas |

No se dispone de benchmark comun en la informacion para comparar rendimiento entre modelos. La alternativa mas directamente comparable es el propio checkpoint previo `exp45-vit-pinkas-pre-unlab-f1k3p-p3`, del que este deriva por ajuste fino.

## Limitaciones y advertencias
- Tamano de entrenamiento muy reducido: 83 lineas reales de 3 paginas, lo que limita la generalizacion a otras paginas o fondos.
- CER 0.3318 y WER 0.8518 en dev implican que aproximadamente un tercio de los caracteres y la mayoria de las palabras se transcriben con errores; no es apto para transcripcion sin revision humana.
- Evaluacion sobre 3 paginas de desarrollo, posiblemente con contraste estirado, por lo que el rendimiento real sobre material sin preprocesar puede diferir.
- Sesgo hacia el dominio Pinkas: manuscritos historicos en cursiva; probable bajo rendimiento en otros estilos, idiomas o documentos modernos.
- Riesgo de alucinacion en CTC: el modelo puede generar secuencias plausibles para lineas ilegibles o ruidosas.
- Restricciones de licencia: el modelo es MIT, pero los datos de entrenamiento (Pinkas Dataset, Rabaev et al., Zenodo 2019) son CC-BY-4.0, por lo que se debe atribuir la fuente en usos derivados.
- El nombre experimental y la version (`old-seed43`) sugieren que es un checkpoint de investigacion, no un modelo listo para produccion.
- No hay idiomas, contexto textual ni cuantizacion documentados; el despliegue en entornos sin PyTorch requiere conversion adicional.

## Enlaces
- Model card en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona DOI o URL en la informacion disponible.
- Archivos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento, `exp42_pinkas/pinkas_augment.py` (referenciado en la model card).
