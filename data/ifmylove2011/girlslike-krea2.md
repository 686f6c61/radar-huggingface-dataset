# ifmylove2011/girlslike-krea2

## Resumen

GirlsLike-Krea2 es un adaptador LoRA (en concreto, un LoKR de rango completo según indica el autor) para generación de imágenes texto-a-imagen, entrenado sobre los modelos base Krea-2-Raw y Krea-2-Turbo de la organización krea. Lo desarrolla el usuario ifmylove2011 y su propósito declarado es la reproducción de rostros y figuras de personajes concretos (el autor lo describe como un experimento de prueba que refleja su propio criterio estético y resultado de entrenamiento). No es un modelo fundacional, sino un peso adicional que se carga junto al modelo base mediante la librería diffusers.

El adaptador incorpora nombres propios como palabras de activación (trigger words), de modo que para generar un personaje concreto es necesario incluir su nombre en el prompt, sin prefijos ni sufijos adicionales. La mayoría de los activadores son en chino, aunque algunos personajes emplean activadores en inglés que aparecen en la marca de agua de las imágenes de ejemplo.

El repositorio tiene 7,2 GB, licencia Apache 2.0, y acumula más de 52.000 descargas y 188 "me gusta" en Hugging Face. Es relevante dentro de la comunidad de personalización de modelos de difusión por su enfoque en similitud facial y por documentar explícitamente parámetros de inferencia (8 pasos, euler + beta, cfg=1, resolución 960x1280) sobre la variante Turbo en fp8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA/LoKR (adaptador de bajo rango) sobre un modelo de difusión texto-a-imagen Krea-2 |
| Parámetros totales | no disponible (pesos del adaptador; el modelo base no se detalla) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantización | El adaptador se distribuye en el repo; las pruebas del autor usan el modelo base en int8/fp8 (krea2 turbo fp8) |
| Idiomas soportados | no disponible (prompts recomendados en inglés; comprensión parcial de chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | diffusers (adaptador LoRA/LoKR); el modelo base en safetensors/fp8 según variante |

## Arquitectura y entrenamiento

El adaptador se entrena como LoKR de rango completo, una variante de descomposición de bajo rango (Kronecker) que el autor eligió por ofrecer un equilibrio entre generalización, detalle y similitud, y por ser más eficaz cuando la calidad del material de entrenamiento no es alta. Se aplica sobre los modelos de difusión Krea-2-Raw y Krea-2-Turbo; el autor indica que, en teoría, funciona sobre ambas variantes. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF/DPO (no aplicables a un adaptador de difusión de este tipo).

Como innovación práctica, el adaptador incorpora los nombres propios de los personajes como palabras de activación, y documenta un conjunto de parámetros de inferencia probados: modelo base krea2 turbo fp8, 8 pasos, sampler euler con beta/beta57, cfg=1, peso del LoRA 1.0 y resolución 960x1280. El autor señala que intensidades de LoRA entre 0.8 y 1.5 son utilizables, y que por encima de 2.0 el rostro empieza a deformarse de forma evidente.

## Capacidades

- Generación de imágenes texto-a-imagen de retratos y figuras de personajes concretos mediante palabras de activación (nombres propios).
- Reproducción de similitud facial en planos medios y cercanos; el rendimiento en planos lejanos es peor según el autor.
- Funciona sobre las variantes Krea-2-Raw y Krea-2-Turbo del modelo base.
- Ajuste de intensidad del adaptador (peso LoRA) para modular fidelidad frente a flexibilidad creativa.
- Comprensión de prompts en inglés (recomendado) y parcial en chino; el autor advierte que la comprensión del chino en Krea-2 sigue siendo limitada (persiste el problema de dibujar "melocotón" como manzana).
- No dispone de tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un adaptador de generación de imagen.

## Casos de uso

- Creación de retratos de personajes con identidad consistente: usando el nombre del personaje como activador y un peso LoRA de 1.0, se obtienen planos medios y cercanos con similitud aceptable, útil para ilustración y narrativa visual.
- Pruebas de concepto y prototipado visual: el flujo documentado (turbo fp8, 8 pasos, cfg=1) permite iterar rápidamente con pocos pasos de muestreo, adecuado para explorar variaciones de encuadre y estilo.
- Generación de material para galerías y demos: el repositorio incluye ejemplos con prompts y flujo de trabajo, lo que facilita reproducir resultados y comparar ajustes de intensidad del adaptador.
- Investigación sobre personalización de modelos de difusión: sirve como caso de estudio de entrenamiento LoKR de rango completo y de su comportamiento con material de baja calidad.
- Integración en pipelines de diffusers: al ser un adaptador cargable, puede incorporarse en scripts de generación por lotes para producir conjuntos de imágenes de un mismo personaje.
- Experimentación con resolución: el autor indica que a 1 MP el resultado es flojo y mejora al subir resolución, por lo que es útil para estudiar el efecto de la resolución en la fidelidad de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta observaciones cualitativas: buena similitud en planos medios y cercanos, mal rendimiento en planos lejanos, mejora al aumentar la resolución por encima de 1 MP, y peor estabilidad en personajes de épocas más antiguas por la limitada similitud del material de origen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base Krea-2 y de su cuantización (el autor usa turbo en fp8). El adaptador en sí añade una sobrecarga pequeña respecto al modelo base.
- GPU recomendadas: no disponible en la información proporcionada; el flujo de referencia (fp8, 8 pasos, 960x1280) sugiere que se ejecutó en hardware con capacidad para fp8.
- ¿Cabe en GPU de consumo? No confirmado. El uso de fp8 y 8 pasos apunta a que es viable en GPUs de gama alta de consumo, pero no hay dato explícito.
- Opciones de despliegue: diffusers (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión en este contexto).
- Latencia y throughput: no disponibles; solo se conoce el número de pasos de muestreo recomendado (8).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros adaptadores LoRA comparables ni datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor declara que es un experimento de prueba y que los resultados son solo para test; pide no usarlo para suplantación, engaño u otros fines inapropiados.
- Riesgo de deformación facial con pesos LoRA superiores a 2.0; el rango recomendado es 0.8-1.5.
- Baja fidelidad en planos lejanos y a resoluciones de 1 MP; mejora al subir resolución.
- Estabilidad desigual según el personaje: los de épocas más antiguas suelen ser menos estables por la limitada similitud del material de entrenamiento.
- Comprensión limitada del chino en el modelo base (confusión de conceptos como "melocotón" por manzana); se recomienda prompt en inglés.
- Requiere incluir la palabra de activación (nombre del personaje) para generar correctamente; sin ella el resultado no será el esperado.
- Licencia Apache 2.0, que permite uso comercial del adaptador, pero el uso de imágenes de personas reales puede acarrear restricciones de derechos de imagen y de privacidad ajenas a la licencia.
- No hay información sobre sesgos demográficos ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifmylove2011/girlslike-krea2
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Galería de la serie (app): https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Fuente de prompts citada (Civitai): https://civitai.com/models/2231696
