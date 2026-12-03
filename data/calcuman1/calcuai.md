# CALCUMAN1/CalcuAI

## Resumen

CalcuAI es un modelo de lenguaje publicado en Hugging Face por el usuario CALCUMAN1 bajo licencia Apache 2.0. Se distribuye principalmente en formato GGUF, lo que lo orienta a inferencia local mediante herramientas como llama.cpp u Ollama, y cuenta con 1.543.714.304 parámetros totales según los metadatos de safetensors del repositorio. El tamaño del repo es de aproximadamente 1 GB, lo que sugiere que los pesos publicados corresponden probablemente a una cuantización de baja precisión de un modelo de mayor tamaño en origen.

La model card publicada es prácticamente vacía: solo contiene la declaración de licencia, sin información sobre arquitectura, datos de entrenamiento, idiomas, benchmarks ni capacidades. El modelo está etiquetado como conversacional y compatible con endpoints, pero no se especifica el pipeline ni la familia arquitectónica a la que pertenece. Con cero descargas y un único like en el momento de la consulta, se trata de un artefacto reciente y sin validación comunitaria.

Por tanto, esta ficha se limita a reflejar los datos verificables de los metadatos del repositorio y marca explícitamente como no disponible todo aquello que el autor no ha documentado. Cualquier evaluación de calidad, rendimiento o idoneidad para producción queda pendiente de validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se distribuye en GGUF; el nivel concreto no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien hay metadatos de safetensors con el recuento de parametros) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. Los metadatos indican 1.543.714.304 parámetros totales y el repositorio se distribuye en formato GGUF, lo que es coherente con un transformer decoder-only cuantizado para inferencia local, pero el autor no confirma familia arquitectónica, tipo de atención, uso de MoE, SSM ni ninguna variante híbrida.

Tampoco hay datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, fases de ajuste supervisado, RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta sección queda como no disponible a la espera de que el autor publique una model card sustantiva.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio sugiere uso en diálogo multi-turno, aunque no hay ejemplos ni evaluación publicada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el artefacto puede servirse a través de la infraestructura de Inference Endpoints de Hugging Face.
- Inferencia local en formato GGUF: apto para motores compatibles con GGUF (llama.cpp, Ollama y derivados).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Pruebas de integración de pipelines GGUF: el modelo puede utilizarse para validar el flujo completo de carga, tokenización e inferencia en llama.cpp u Ollama antes de desplegar un modelo mayor, dado su reducido tamaño en disco (aproximadamente 1 GB).
- Experimentación con endpoints de Hugging Face: al estar etiquetado como `endpoints_compatible`, sirve para probar el despliegue gestionado con un artefacto pequeño y de coste bajo.
- Prototipado de interfaces conversacionales: la etiqueta `conversational` permite usarlo como sustituto provisional en demos de chat mientras se evalúa un modelo de producción, sin comprometer recursos de GPU.
- Evaluación comparativa de cuantizaciones: útil como caso de estudio para medir la degradación de calidad entre distintos niveles de cuantización GGUF de un mismo modelo base, si el autor publica variantes.
- Docencia y formación: su licencia Apache 2.0 y su tamaño manejable lo hacen adecuado para ejercicios de despliegue local de LLM en entornos con hardware limitado.
- Base para fine-tuning experimental: la licencia permisiva permite adaptarlo, aunque la ausencia de documentación sobre datos de entrenamiento obliga a auditar previamente los sesgos y la calidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con un repo de aproximadamente 1 GB en GGUF, la inferencia en CPU o en GPU con 2-4 GB de VRAM es plausible para cuantizaciones de 4-5 bits, aunque el nivel exacto de cuantización no está documentado.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM podría alojarlo en cuantización baja, pero no hay confirmación del autor.
- GPU consumer: probablemente sí en tarjetas tipo GTX 1650, RTX 3050 o superiores, sujeto a verificación empírica.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; también Inference Endpoints de Hugging Face por la etiqueta `endpoints_compatible`. vLLM y TGI no están confirmados para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El autor no documenta la familia del modelo ni su modelo base, y no se han identificado alternativas directamente comparables con la información proporcionada.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre arquitectura, datos de entrenamiento, idiomas ni evaluación, lo que impide valorar su calidad de forma rigurosa.
- Riesgo de alucinación: desconocido, pero sin benchmarks ni evaluación publicada debe asumirse un riesgo alto en usos sensibles.
- Sesgos: no documentados; la ausencia de información sobre el corpus de entrenamiento impide auditar sesgos de género, idioma o dominio.
- Cobertura idiomática: no declarada; no se puede garantizar un rendimiento aceptable en castellano.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero el usuario debe verificar de forma independiente que los datos de entrenamiento del modelo base no impongan restricciones adicionales.
- Madurez: cero descargas y un único like en el momento de la consulta; no hay validación comunitaria ni informes de terceros.
- Producción: no recomendado para entornos productivos sin una evaluación previa propia de calidad, latencia y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/CALCUMAN1/CalcuAI
