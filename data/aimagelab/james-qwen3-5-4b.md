# aimagelab/JAMES-Qwen3.5-4b

## Resumen

JAMES-Qwen3.5-4b es un artefacto de investigación publicado por el laboratorio aimagelab (Universidad de Módena y Reggio Emilia) que combina dos componentes sobre el modelo base Qwen3.5-4B: una lente jacobiana denominada J-List y un clasificador de alucinaciones llamado JAMES. No se trata de un modelo generativo nuevo, sino de un conjunto de pesos auxiliares (0,4 GB) que permiten inspeccionar el estado interno de un modelo de visión-lenguaje y detectar menciones de objetos que el modelo describe pero que no aparecen en la imagen.

El componente J-List está formado por 31 matrices de 2560x2560 en fp16, una por cada capa del decodificador (0 a 30), que proyectan el estado de los tokens visuales a la base de la capa final, donde la matriz de desanclaje W_U lo interpreta como una distribución de tokens. El componente JAMES es un clasificador sobre las menciones de objetos del conjunto CHAIR, con 255 características: 93 componentes PCA del estado residual en el índice 12 más la evidencia de J-List en 32 capas.

Su relevancia radica en que aborda el problema de la detección de alucinaciones en modelos de visión-lenguaje desde una perspectiva de interpretabilidad mecanicista, en lugar de depender únicamente de la salida textual. Al publicarse bajo licencia Apache 2.0 y con un pipeline de uso sencillo, permite a investigadores reproducir y extender el análisis sobre un modelo de 4B parámetros ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente jacobiana (31 matrices 2560x2560 fp16) + clasificador lineal sobre características residuales y de evidencia |
| Parametros totales | No disponible (el repositorio ocupa 0,4 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | No disponible (pesos en fp16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`jlist.safetensors`, `james.safetensors`) |

## Arquitectura y entrenamiento

J-List es una lente jacobiana: un conjunto de 31 matrices que aproximan la transformación lineal entre el estado de un token visual en cada capa del decodificador y la base de la capa final del modelo. Al aplicar W_U sobre la proyección resultante se obtiene una distribución de tokens que refleja qué palabras "ve" el modelo en cada capa para un token visual dado. Esta técnica permite rastrear cómo se construye la representación visual a lo largo de la red.

JAMES es un clasificador de alucinaciones entrenado sobre las menciones de objetos del benchmark CHAIR, que evalúa descripciones de imágenes. Utiliza 255 características: 93 componentes principales del estado residual en el índice de hidden state 12, más la evidencia derivada de J-List en 32 capas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esta información no está disponible. La revisión del modelo base utilizada es `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`.

## Capacidades

- Detección de alucinaciones en descripciones de imágenes: clasifica si una mención de objeto en la descripción generada por el modelo base está respaldada por la imagen.
- Interpretabilidad de tokens visuales: J-List permite proyectar estados visuales de cada capa a la distribución de tokens final, facilitando el análisis mecanicista.
- Análisis por capas: la evidencia se computa en 32 capas, lo que permite estudiar en qué profundidad se origina la señal de alucinación.
- Integración con el modelo base Qwen3.5-4B mediante el pipeline `JamesPipeline`.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo propias; estas dependen del modelo base y no están descritas en la información disponible.

## Casos de uso

- Auditoría de modelos de visión-lenguaje en producción: usar JAMES para marcar descripciones de imágenes con posibles objetos alucinados antes de servirlas a un usuario final, reduciendo el riesgo de información falsa.
- Investigación en interpretabilidad mecanicista: emplear J-List para estudiar cómo se transforma la representación de un token visual a lo largo de las 31 capas del decodificador y en qué punto aparece la señal de un objeto inexistente.
- Evaluación comparativa de alucinaciones: aplicar el clasificador sobre las salidas de Qwen3.5-4B en el benchmark CHAIR para obtener métricas reproducibles de fidelidad visual.
- Desarrollo de técnicas de mitigación: usar la evidencia por capas de JAMES para identificar las capas donde se origina la alucinación y diseñar intervenciones (por ejemplo, edición de activaciones) dirigidas.
- Docencia y formación: el pipeline de dos líneas de código facilita demostraciones prácticas sobre detección de alucinaciones en cursos de IA.
- Base para extensiones: al ser Apache 2.0, permite reentrenar el clasificador sobre otros conjuntos de datos o adaptar la lente a otros modelos de la familia Qwen.
- Validación de pipelines de captioning: integrar JAMES como filtro en sistemas de generación automática de descripciones de imágenes para catálogos, accesibilidad o moderación de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB en fp16; el modelo base Qwen3.5-4B requiere VRAM adicional según su cuantización (no especificada en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base (4B), es plausible su ejecución en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño del artefacto (0,4 GB) es reducido, pero el modelo base condiciona el requisito total.
- Opciones de despliegue: pipeline propio `james` (`JamesPipeline.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JAMES-Qwen3.5-4b | Lente jacobiana + clasificador de alucinaciones | No disponible (base 4B) | No disponible | Apache 2.0 | Hugging Face |
| Modelos de detección de alucinaciones VLM (genéricos) | Clasificadores supervisados | No disponible | No aplica | Variable | No disponible |
| Qwen3.5-4B (modelo base) | VLM generativo | 4B | No disponible | No disponible | Hugging Face |

No se dispone de información sobre modelos comparables directos en la documentación proporcionada; la comparativa con alternativas específicas de detección de alucinaciones no está disponible.

## Limitaciones y advertencias

- El clasificador JAMES está entrenado específicamente sobre las menciones de objetos del benchmark CHAIR; su generalización a otros dominios, idiomas o tipos de alucinación (relaciones, atributos, acciones) no está documentada.
- La lente J-List está calibrada para la revisión concreta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` del modelo base; cambios en dicha revisión pueden invalidar las proyecciones.
- No se documentan sesgos conocidos, pero al derivarse de un modelo base y de un dataset de descripciones de imágenes, puede heredar sesgos de ambos.
- Riesgo de falsos positivos y negativos en la detección: no se publican métricas de precisión, recall ni F1 en la información disponible.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el uso del modelo base Qwen3.5-4B está sujeto a su propia licencia, no especificada aquí.
- No se especifican idiomas soportados; el pipeline y el clasificador se han validado presumiblemente en inglés (dataset CHAIR), lo que limita su uso directo en castellano sin validación adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- [Hugging Face: aimagelab/JAMES-Qwen3.5-4b](https://huggingface.co/aimagelab/JAMES-Qwen3.5-4b)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- No se han encontrado enlaces adicionales (papers, blogs, repositorios o demos) en la información proporcionada.
