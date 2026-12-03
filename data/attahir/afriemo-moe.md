# Attahir/AfriEMO-MOE

## Resumen

AfriEmo-LF-MoE es un modelo de clasificación multilabel de emociones desarrollado por el autor Attahir para 15 lenguas africanas, construido sobre el codificador multilingüe AfroXLMR-Social (Tadesse/AfroXLMR-Social). El modelo resuelve la detección de seis categorías emocionales en textos de lenguas de bajos recursos, un escenario donde los modelos multilingües genéricos suelen degradarse por falta de datos por idioma. Su propuesta técnica es una arquitectura de mezcla de expertos organizada por familia lingüística (LF-MoE): un codificador compartido extrae representaciones contextuales y un enrutador determinista asigna cada idioma a una cabeza de clasificación especializada según su familia lingüística.

El modelo tiene 559.890.432 parámetros y una longitud máxima de secuencia de 256 tokens durante el entrenamiento. Se distribuye con licencia MIT, en formato safetensors para el codificador y un fichero PyTorch separado para las cabezas expertas, junto con un mapeo JSON de idioma a experto. Está pensado para investigación y experimentación en PLN africano, no como un clasificador de producción de alta precisión: su Macro-F1 medio reportado es de 53,9 %, una mejora de 0,8 puntos sobre el ajuste fino multilingüe convencional.

La relevancia actual del modelo es doble: por un lado, aporta cobertura de emoción en lenguas africanas escasamente atendidas (amárico, hausa, yoruba, zulú, etc.); por otro, sirve como banco de pruebas reproducible para comparar estrategias de enrutamiento de expertos (por idioma, por familia, por script, aleatorio) sobre un mismo codificador y un mismo conjunto de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R) con mezcla de expertos por familia lingüística (LF-MoE); codificador compartido AfroXLMR-Social más cabezas de clasificación por familia |
| Parámetros totales | 559.890.432 |
| Parámetros activos | no disponible (el enrutamiento es determinista por familia, no disperso por token; no se reporta recuento de parámetros activos) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 15: amh, ary, hau, ibo, kin, orm, pcm, por, som, swa, tir, vmw, xho, yor, zul (más etiqueta multilingual) |
| Licencia | MIT |
| Formato de pesos | safetensors (codificador compartido) y .pt de PyTorch (cabezas expertas); tokenizer.json y tokenizer_config.json; expert_mapping.json |

## Arquitectura y entrenamiento

La arquitectura consta de cinco piezas: un codificador compartido AfroXLMR-Social que produce representaciones contextuales multilingües; metadatos de idioma y familia lingüística asociados a cada entrada; un enrutador determinista que asigna cada idioma a su familia; cabezas de clasificación independientes por familia, que comparten parámetros entre lenguas emparentadas; y una salida multilabel con seis categorías emocionales mediante clasificación sigmoidea. A diferencia del enrutamiento por idioma (una cabeza por lengua), el enrutamiento por familia permite que lenguas relacionadas compartan parámetros y aprovechen señal mutua.

El entrenamiento se realizó sobre el conjunto AfriEmo (56.308 instancias, 15 lenguas) con un split 90/10 de entrenamiento y test, en PyTorch con Hugging Face Transformers, optimizador AdamW, tasa de aprendizaje 1e-5, 5 épocas, batch de 16 en entrenamiento y 32 en evaluación, y semilla 84. La métrica principal es Macro-F1. No se documenta en la información disponible el uso de RLHF, DPO ni fases de alineación; se trata de un ajuste supervisado de clasificación. El trabajo compara seis configuraciones de enrutamiento sobre el mismo codificador, lo que constituye su principal innovación metodológica: un estudio controlado del efecto de agrupar lenguas por familia, script o identidad individual.

## Capacidades

- Clasificación multilabel de emociones en texto para 15 lenguas africanas, con seis categorías emocionales y activación sigmoidea por etiqueta.
- Extracción de representaciones contextuales multilingües mediante el codificador AfroXLMR-Social (la model card lo etiqueta también como feature-extraction).
- Enrutamiento determinista por familia lingüística: requiere conocer el identificador de idioma de la entrada para seleccionar la cabeza experta correcta.
- Compartición de parámetros entre lenguas de la misma familia, lo que beneficia a lenguas con pocos datos dentro de un mismo grupo.
- Soporte multilingüe simultáneo en un único artefacto, sin necesidad de un modelo separado por idioma.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, visión ni audio: es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Monitorización de sentimiento y emoción en redes sociales africanas: el modelo clasifica publicaciones multilingües en seis emociones y permite agregar por país o familia lingüística, aprovechando que un mismo despliegue cubre 15 lenguas.
- Investigación comparativa en PLN de bajos recursos: sirve como línea base reproducible para medir el efecto de estrategias de enrutamiento (por idioma, familia, script o aleatorio) sobre AfroXLMR-Social con el split y la semilla documentados.
- Análisis de opinión en atención al cliente multilingüe: integrado como paso de etiquetado previo, permite enrutar conversaciones hacia agentes humanos según la emoción detectada en hausa, swahili o yoruba, entre otras.
- Estudios sociolingüísticos y de salud mental: permite cuantificar la distribución emocional en corpus de lenguas africanas y comparar patrones entre familias lingüísticas con una única herramienta homogénea.
- Filtrado y enriquecimiento de corpus: las representaciones del codificador y las etiquetas emocionales pueden usarse para anotar automáticamente grandes volúmenes de texto antes de un etiquetado humano, reduciendo coste en lenguas donde faltan anotadores.
- Evaluación de sesgos y robustez por lengua: al tener métricas por idioma (per_language_macro_f1.csv), es útil para auditar en qué lenguas el rendimiento cae y diseñar recogida de datos dirigida.
- Docencia y prototipado de arquitecturas MoE: la separación entre codificador safetensors y cabezas en .pt con un mapeo JSON explícito facilita explicar y modificar el enrutamiento en un curso o taller.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre AfriEmo con AfroXLMR-Social (Macro-F1 medio, %):

| Configuración | Macro-F1 medio (%) |
|---|---|
| Multilingual Fine-Tuning (MFT) | 53,1 |
| Language-Wise MoE (LW-MoE) | 51,6 |
| Language-Script MoE (LS-MoE) | 53,0 |
| Language-Family MoE (LF-MoE) | 53,9 |
| Family-Script MoE (FS-MoE) | 53,4 |
| Random-MoE | 53,2 |

Comparación de codificadores (Macro-F1 medio, %):

| Codificador | Configuración | Macro-F1 medio (%) |
|---|---|---|
| AfroXLMR-Social | LF-MoE | 53,9 |
| AfroXLMR-Social | MFT | 53,1 |
| AfriBERTa-large | LF-MoE | 37,3 |
| AfriBERTa-large | MFT / LS-MoE | 39,5 |

La ventaja de LF-MoE depende del codificador: se mantiene con AfroXLMR-Social pero se invierte con AfriBERTa-large. A nivel de lengua, LF-MoE destaca en oromo, mientras que FS-MoE rinde mejor en amárico y hausa. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: con 559,9 M de parámetros en fp32, los pesos ocupan aproximadamente 2,2 GB; en fp16 unos 1,1 GB; en int8 unos 0,56 GB. El repo de 2,3 GB es coherente con pesos en fp32 más ficheros auxiliares.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en fp16; una RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para lotes grandes, una A100 o H100 aportan margen de throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con 4 GB o más, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (librería declarada), Text Embeddings Inference (tag text-embeddings-inference) y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama, vLLM o TGI para este artefacto concreto; las cabezas expertas en .pt y el mapeo JSON requieren lógica de carga personalizada, por lo que un servidor genérico puede no bastar sin adaptación.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con secuencias de hasta 256 tokens y un encoder base, la latencia esperada es de milisegundos por muestra en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Macro-F1 reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AfriEmo-LF-MoE (este) | 559,9 M | 256 tokens | Clasificación multilabel de emociones, 15 lenguas | 53,9 % (AfriEmo) | MIT | Hugging Face |
| AfroXLMR-Social con MFT | no disponible | no disponible | Clasificación multilabel de emociones, 15 lenguas | 53,1 % (AfriEmo) | según modelo base | Hugging Face (Tadesse/AfroXLMR-Social) |
| AfroXLMR-Social con AfriBERTa-large | no disponible | no disponible | Clasificación multilabel de emociones, 15 lenguas | 37,3 % (LF-MoE) / 39,5 % (MFT) | según modelo base | Hugging Face |
| Modelos multilingües genéricos tipo XLM-R base | ~278 M | 512 tokens | Clasificación y extracción de características | no disponible para AfriEmo | MIT | Hugging Face |

La comparación directa más útil es contra las propias variantes de enrutamiento del estudio, ya que no se dispone de resultados de otros modelos de emociones africanas en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento moderado: un Macro-F1 medio de 53,9 % implica que aproximadamente la mitad de las etiquetas por clase no se recuperan correctamente; no es adecuado como único sistema en decisiones sensibles.
- Dependencia del identificador de idioma: el enrutamiento es determinista y exige conocer la lengua de la entrada; una identificación errónea envía el texto a una cabeza experta inadecuada y degrada la predicción.
- Ventaja no universal: con AfriBERTa-large, LF-MoE queda por debajo de MFT y LS-MoE (37,3 % frente a 39,5 %), por lo que la elección de codificador condiciona el resultado.
- Contexto corto: 256 tokens limitan el análisis de documentos largos; los textos deben truncarse o segmentarse.
- Cobertura lingüística acotada a 15 lenguas; otras lenguas africanas no están soportadas y el comportamiento fuera de distribución es incierto.
- Riesgo de sesgo: el corpus AfriEmo y las anotaciones emocionales pueden reflejar sesgos culturales y de anotador; no se documentan análisis de sesgo en la información disponible.
- Licencia MIT permite uso comercial, pero el modelo base AfroXLMR-Social puede tener sus propias condiciones que conviene verificar antes de desplegar en producción.
- Artefacto no estándar: las cabezas expertas en .pt y el mapeo JSON requieren código de carga específico; no es un pipeline de Transformers de un solo comando sin adaptación.
- Sin datos de benchmarks estándar ni de latencia/throughput publicados; cualquier estimación de producción debe medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/AfriEMO-MOE
- Modelo base: https://huggingface.co/Tadesse/AfroXLMR-Social
- Dataset AfriEmo: https://huggingface.co/datasets/Tadesse/AfriEmo
