# lhemerly/cellgemma-e4b-q4-webgpu

## Resumen

CellGemma E4B Q4_0 for WebGPU es una cuantización comunitaria del modelo CellGemma E4B de Google DeepMind, publicada por el usuario lhemerly. No se trata de un lanzamiento oficial de Google. El modelo original está orientado a la predicción de cambios en la expresión génica bajo condiciones experimentales, un caso de uso de investigación computacional en biología de células individuales (single-cell). Esta versión concreta traslada los pesos principales a 4 bits (Q4_0) y los divide en 36 archivos que suman 4,05 GiB, con el objetivo de ejecutar el modelo en el navegador mediante WebGPU.

La relevancia de esta ficha radica en que ejemplifica una tendencia práctica: adaptar modelos científicos especializados a entornos de inferencia ligeros y locales, en este caso el navegador, sin depender de infraestructura GPU dedicada en servidor. El repositorio ocupa 4,5 GB e incluye tokenizador, perfiles de control, anotaciones génicas y decodificadores de dataset sin modificar respecto a los activos originales.

Es importante subrayar que el autor advierte explícitamente de que esta cuantización no ha demostrado igualar la precisión del modelo original, y que el modelo está destinado únicamente a investigación computacional y educación, nunca a diagnóstico, atención clínica ni decisiones médicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tag `gemma4_text`), derivada de la familia Gemma; detalles completos no disponibles |
| Parametros totales | No disponible (la denominación E4B sugiere una variante eficiente de la familia Gemma, pero el dato exacto no se especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (4 bits), pesos divididos en 36 archivos (4,05 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato binario propio con manifiesto propio; no es GGUF ni un checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo base es CellGemma E4B de Google DeepMind, un modelo de la familia Gemma especializado en datos de células individuales. La arquitectura subyacente corresponde a un transformer de texto (tag `gemma4_text`), aunque la información proporcionada no detalla el número exacto de capas, dimensión oculta, cabezas de atención ni la longitud de contexto. Tampoco se especifican los datos de entrenamiento del modelo original: número de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta publicación concreta no reside en el entrenamiento, sino en el proceso de cuantización y empaquetado: los pesos principales se convierten a 4 bits Q4_0 y se dividen en 36 archivos con un manifiesto y formato binario propios, diseñados para su carga en un runtime WebGPU. El tokenizador, los perfiles de control, las anotaciones génicas y los decodificadores de dataset se mantienen idénticos a los activos originales de Google. No se documentan técnicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Predicción de cambios en la expresión génica bajo condiciones experimentales, que es la tarea central del modelo original.
- Procesamiento de datos de células individuales (single-cell), con tokenizador y anotaciones génicas incluidas.
- Generación de texto en el sentido de que el pipeline declarado es `text-generation`, aunque la finalidad real es la predicción científica.
- Ejecución en navegador mediante WebGPU, gracias al runtime y la interfaz web publicados por el autor.
- Perfiles de control y decodificadores de dataset heredados del modelo original.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.

## Casos de uso

- Investigación en expresión génica: el modelo permite generar hipótesis sobre cómo cambia la expresión de genes bajo condiciones experimentales concretas, lo que sirve como punto de partida para diseñar experimentos de laboratorio que validen esas predicciones.
- Educación en biología computacional: al ejecutarse en el navegador vía WebGPU, estudiantes pueden experimentar con predicciones de expresión génica sin necesidad de infraestructura GPU dedicada, usando el runtime y la interfaz web del autor.
- Prototipado rápido de pipelines single-cell: los decodificadores de dataset y las anotaciones génicas incluidos permiten integrar el modelo en flujos de análisis exploratorio de datos de células individuales.
- Demostraciones interactivas en web: la cuantización Q4_0 y el formato dividido en 36 archivos facilitan servir el modelo como demo educativa en una página web, reduciendo la barrera de acceso.
- Validación de hipótesis previa a experimentos costosos: los investigadores pueden priorizar qué condiciones experimentales merecen validación independiente, usando las predicciones como filtro inicial.
- Exploración de cuantización para modelos científicos: este repositorio sirve como referencia técnica para quienes quieran adaptar modelos de dominio científico a formatos de 4 bits y entornos WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 4,5 GB y los pesos cuantizados suman 4,05 GiB en 36 archivos; se requiere espacio en disco o almacenamiento de navegador suficiente para alojarlos.
- El destino principal es la ejecución en navegador mediante WebGPU, por lo que se necesita un navegador compatible con WebGPU y una GPU integrada o dedicada que lo soporte.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato de pesos es propio y no GGUF ni Transformers.
- No se dispone de datos de latencia ni throughput estimados.
- El runtime de referencia es el proyecto CellGemma WebGPU del mismo autor, disponible en GitHub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma E4B Q4_0 WebGPU (este) | No disponible | No disponible | Apache 2.0 | Binario propio con manifiesto | Hugging Face, 4,5 GB |
| google/cellgemma-e4b (original) | No disponible | No disponible | No disponible en la informacion | Checkpoint original | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El autor advierte de que esta cuantización no ha demostrado igualar la precisión del modelo original de Google.
- El modelo predice cambios en la expresión génica, no eficacia de tratamientos, seguridad ni resultados clínicos.
- Uso previsto exclusivamente para investigación computacional y educación.
- Prohibido su uso para diagnóstico, atención al paciente o decisiones médicas.
- Las predicciones son hipótesis que requieren validación independiente.
- No es un lanzamiento oficial de Google; es una cuantización comunitaria.
- El formato de pesos es propio y no compatible con herramientas estándar como GGUF o Transformers, lo que limita su portabilidad.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el uso previsto declarado por el autor restringe el ámbito a investigación y educación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhemerly/cellgemma-e4b-q4-webgpu
- Modelo base original: https://huggingface.co/google/cellgemma-e4b
- Runtime y UI WebGPU: https://github.com/lhemerly/cellgemma-webgpu
