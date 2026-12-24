# dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad

## Resumen

Hy4.1-Flash-INT4-W4A8-FP8-rad es una conversión experimental publicada por el usuario dad-vibes del checkpoint cuantizado en INT4 de Tencent (tencent/Hy4.1-flash-INT4), empaquetada en el formato `.rad` que consume la librería Radiance. No es un modelo entrenado desde cero: se trata de un reempaquetado de pesos orientado a la ejecución de inferencia en el ecosistema Radiance, con expertos en 4 bits, atención en FP8 y escalas BF16 en grupos de 128.

El artefacto es relevante para quienes experimentan con despliegue de modelos MoE cuantizados de gran tamaño: agrupa 43.534 tensores en un único archivo de 199,42 GiB dividido en 20 partes, conserva las tablas Engram en BF16 y la torre de visión, y añade 12 constantes Engram propias de la conversión. El autor advierte explícitamente de que la compatibilidad con Radiance estándar no está verificada y de que se requiere un ajuste específico (`num-speculative-tokens` a 0).

Al ser una conversión reciente (creada el 24 de diciembre de 2026) con 0 descargas y 0 likes, no hay evidencia pública de precisión ni de rendimiento. La información disponible se limita a la model card y a los metadatos del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo MoE con expertos enrutados, segun la referencia a "routed experts" de la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (W4A8) para expertos enrutados, FP8 para atención, escalas BF16 en grupos de 128, bloques de escala FP8 de 128x128 en atención |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License, con términos adicionales en la sección 10) |
| Formato de pesos | `.rad` (librería Radiance); archivo de 214.128.791.552 bytes (199,42 GiB) dividido en 20 partes de 10 GiB |

## Arquitectura y entrenamiento

La model card describe la conversión, no el entrenamiento. Según el autor, el archivo contiene 43.534 pesos que preservan los valores de expertos en 4 bits y escalas BF16 en grupos de 128, la atención en FP8 con bloques de escala de 128x128, las tablas Engram originales en BF16 y la torre de visión. La conversión modifica la convención de empaquetado, añade 12 constantes Engram y omite 131 tensores DFly2.1.

El proceso parte del checkpoint INT4 de Tencent (commit `511b3709fccd1889fbc2f5abb8b957fbdbaf1872`), y el autor indica que la salida del conversor se comprobó contra los 2.082 tensores fuente retenidos y las constantes generadas. Esa verificación cubre únicamente los datos almacenados, no la precisión ni la velocidad de inferencia. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF, DPO, etc.).

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base tencent/Hy4.1-flash-INT4, no documentadas en detalle en la información disponible.
- Visión: la conversión conserva la torre de visión del modelo base, por lo que el artefacto incluye pesos multimodales.
- Expertos enrutados (MoE): el modelo mantiene la estructura de expertos del base, con cuantización INT4 en los expertos enrutados.
- Decodificación especulativa: la model card indica desactivarla (`num-speculative-tokens` a 0), lo que sugiere dependencia del muestreador de Radiance pero sin garantías de correctitud.
- Atención en FP8 con escalas por bloques de 128x128: apta para kernels FP8 en hardware compatible.
- Soporte de tool calling, function calling, agentes, capacidades multilingües o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en cuantización de MoE: analizar cómo se degrada la precisión al pasar los expertos de un modelo grande a INT4 W4A8 y atención FP8. Adecuado porque el artefacto aísla la conversión de pesos y permite comparar contra el checkpoint original.
- Despliegue experimental con Radiance: probar el formato `.rad` y la carga de 43.534 tensores en un clúster de GPU con suficiente memoria. Útil para equipos que ya usan la librería Radiance y quieren validar el formato con un modelo real.
- Pruebas de pipeline multimodal: al conservar la torre de visión, el modelo puede emplearse en experimentos de visión-lenguaje, siempre que se confirmen las capacidades del base.
- Evaluación de requisitos de memoria: con 199,42 GiB de pesos, sirve como caso de referencia para planificar clústeres de inferencia y particionado en modelos llama.cpp/vLLM con soporte de cuantización mixta.
- Auditoría de licencia: útil para estudiar la aplicación de la Tencent Hy License (sección 10) en artefactos derivados y entender el tratamiento de redistribuciones.
- Docencia y divulgación técnica: como ejemplo de cómo se documenta una conversión de pesos con verificación de integridad mediante SHA-256 y partes consecutivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 199,42 GiB en disco; con overhead de activaciones, KV cache y buffers, se necesitará un clúster con, al menos, 200-240 GiB de memoria total. Cifra concreta no disponible en la información proporcionada.
- GPU recomendadas: no disponible explícitamente; por el tamaño del modelo se requieren configuraciones multi-GPU (por ejemplo, varias A100/H100 de 80 GB). No consta soporte verificado en RTX 4090.
- GPU consumer: no cabe en una sola GPU consumer; haría falta sharding en varias tarjetas o descarga a disco, algo que Radiance podría no soportar.
- Opciones de despliegue: Radiance (formato `.rad`); el autor indica que Brilliance no es compatible hasta la próxima release y que la compatibilidad con Radiance estándar no está verificada. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card aclara que la verificación realizada cubre los datos almacenados, no la velocidad.

## Comparativa con modelos similares

| Modelo | Formato | Tamano en disco | Licencia | Estado |
|---|---|---|---|---|
| dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad | `.rad` (Radiance) | 214,1 GB | tencent-hy-license | Experimental, 0 descargas |
| tencent/Hy4.1-flash-INT4 (base) | Checkpoint INT4 de Tencent | no disponible | tencent-hy-license | Modelo oficial de Tencent |
| Brilliance (builds de Hy4.1 Flash INT4) | Formatos Brilliance | no disponible | tencent-hy-license | Anunciado soporte en próxima release |

## Limitaciones y advertencias

- El autor advierte de que la compatibilidad con Radiance estándar no está verificada y de que los usuarios de Brilliance deben esperar a la próxima release antes de usar este modelo.
- Es obligatorio usar escalas de activación FP8 por token para los expertos enrutados; si el runtime no las soporta, la inferencia puede ser incorrecta.
- Debe fijarse `num-speculative-tokens` a 0; no emplear decodificación especulativa con este artefacto.
- La verificación del conversor solo cubre los datos almacenados frente a los 2.082 tensores fuente retenidos y las constantes generadas; no hay garantía de precisión ni de rendimiento.
- Los 131 tensores DFly2.1 del modelo base están omitidos; cualquier funcionalidad asociada a esa componente no estará presente.
- La licencia tencent-hy-license incluye términos adicionales en la sección 10; es imprescindible revisarla antes de cualquier uso comercial o redistribución.
- Al ser una conversión experimental con 0 descargas, no hay evidencia pública de robustez en producción; el riesgo de alucinación y los sesgos dependerán del modelo base, no documentados en la información disponible.
- Los idiomas soportados no están indicados, por lo que no puede asumirse cobertura multilingüe sin verificación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4 (commit `511b3709fccd1889fbc2f5abb8b957fbdbaf1872`)
- Licencia: https://huggingface.co/dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad/blob/main/LICENSE
- Notas de la conversión: https://huggingface.co/dad-vibes/Hy4.1-Flash-INT4-W4A8-FP8-rad/blob/main/NOTICE
- Notas de release de Brilliance: https://github.com/adamczhang/Brilliance/releases
