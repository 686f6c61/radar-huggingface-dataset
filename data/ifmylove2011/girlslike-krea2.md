# ifmylove2011/girlslike-krea2

## Resumen

GirlsLike-Krea2 es un adaptador LoRA/LoKR de bajo rango publicado por el usuario ifmylove2011 sobre el modelo base de difusión Krea-2 (variantes Raw y Turbo) de Krea. Su propósito es inyectar en el modelo base la capacidad de generar retratos fotorrealistas de personas concretas —mayoritariamente figuras femeninas del ámbito público— a partir de un disparador textual (trigger word) asociado a cada identidad. El autor lo describe explícitamente como un experimento de prueba para validar su esquema de entrenamiento de LoKR de rango completo sobre Krea-2 Raw cuantizado a int8, y no como un producto final.

El repositorio agrupa decenas de adaptadores individuales, cada uno identificado por un sufijo (por ejemplo `girlslikekrea2_zm` o `girlslikekrea2_YuJiMin`) que actúa como palabra de activación. Técnicamente es un LoKR de rango completo, elegido por el autor por su equilibrio entre generalización, detalle y fidelidad de identidad, y por su robustez cuando el material de entrenamiento no es de alta calidad. El peso combinado del repo es de 6,9 GB, coherente con la acumulación de múltiples adaptadores sobre un modelo base de gran tamaño.

La relevancia actual del proyecto es doble: por un lado, demuestra la viabilidad de entrenar adaptadores de identidad sobre la arquitectura Krea-2 con cuantización int8; por otro, expone con claridad las limitaciones prácticas del ecosistema (sesgo hacia el inglés en los prompts, degradación en planos lejanos, dificultad para distinguir conceptos en chino). El modelo se distribuye bajo licencia Apache 2.0 y se integra en el ecosistema diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoKR / LoRA (adaptador de bajo rango) sobre modelo de difusión Krea-2 |
| Parametros totales | no disponible (adaptador; el modelo base no declara recuento en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | Adaptador entrenado sobre Krea-2 Raw int8; inferencia de referencia con Krea-2 Turbo fp8 |
| Idiomas soportados | no disponible oficialmente; los prompts funcionan mejor en ingles, con soporte parcial de chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ecosistema diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoKR (Low-rank Kronecker factorization) de rango completo, una variante de descomposición tensorial de bajo rango que el autor selecciona frente a LoRA convencional tras probar varios esquemas. Según la model card, esta elección proporciona un equilibrio más estable entre generalización, preservación de detalle y similitud de identidad, y resulta más eficaz cuando el dataset de entrenamiento no es de alta calidad. El entrenamiento se realizó sobre Krea-2 Raw cuantizado a int8, y el adaptador resultante es compatible tanto con Krea-2 Raw como con Krea-2 Turbo.

No se documentan en la información disponible el número de pasos, el tamaño del dataset por identidad, la composición de las imágenes de entrenamiento ni si se aplicaron técnicas de regularización o *prior preservation*. Cada identidad se entrena con su nombre real como palabra de activación, sin prefijos ni sufijos; cuando el disparador es en inglés, aparece indicado en la marca de agua de las imágenes de ejemplo con el formato `girlslikekrea2 for xxx`. La configuración de inferencia recomendada por el autor es Krea-2 Turbo fp8, 8 pasos, sampler `euler` con scheduler `beta`/`beta57`, CFG = 1, fuerza del LoRA = 1.0 y resolución 960×1280.

## Capacidades

- Generación text-to-image de retratos fotorrealistas de identidades concretas mediante palabra de activación.
- Fidelidad de identidad aceptable en planos medios y primeros planos; el autor reconoce que en planos lejanos la similitud se degrada.
- Compatibilidad con los dos checkpoints base de Krea-2: Raw (mayor calidad, más pasos) y Turbo (pocos pasos, fp8).
- Rango de fuerza del adaptador utilizable entre 0.8 y 1.5; por encima de 2.0 la cara empieza a deformarse de forma evidente.
- Soporte de prompts en inglés (mejor seguimiento) y en chino (comprensión parcial, con errores semánticos documentados por el autor, como representar "melocotón" como manzana).
- Integración nativa con la librería `diffusers` y con el pipeline `text-to-image`.
- No incluye tool calling, razonamiento multi-paso, agentes, visión ni audio: es exclusivamente un generador de imágenes.

## Casos de uso

- Pruebas de investigación sobre adaptadores de identidad: el repositorio sirve como banco de experimentación para evaluar cómo se comporta un LoKR de rango completo sobre Krea-2 con distintos niveles de fuerza (0.8–1.5) y resoluciones.
- Prototipado de retratos sintéticos para proyectos creativos: con prompts en inglés y resolución 960×1280 se obtienen primeros planos consistentes, útiles para maquetas de ilustración o narrativa visual.
- Validación de pipelines de generación con Turbo fp8: al requerir solo 8 pasos con CFG = 1, permite iterar rápido en entornos con recursos limitados antes de pasar a Raw.
- Estudio comparativo de cuantizaciones: el adaptador se entrenó sobre int8 y se infiere sobre fp8, lo que permite medir la pérdida de fidelidad entre precisiones en un caso controlado.
- Investigación sobre sesgos lingüísticos en modelos de difusión: el comportamiento documentado con prompts en chino (confusión de conceptos) es un caso útil para analizar la cobertura multilingüe de Krea-2.
- Docencia y divulgación sobre LoRA/LoKR: el repositorio incluye ejemplos con parámetros completos (sampler, scheduler, pasos, CFG, resolución), lo que facilita reproducir el flujo en talleres técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta observaciones cualitativas del autor: buena similitud en planos medios y primeros planos, degradación en planos lejanos y a 1 MP, mejora al aumentar la resolución, y deformación facial con fuerzas del adaptador superiores a 2.0.

## Requisitos de hardware

- El adaptador en sí ocupa parte de los 6,9 GB del repositorio completo (que agrupa decenas de identidades); cada LoKR individual es mucho más pequeño que esa cifra, aunque el tamaño exacto por adaptador no está disponible.
- El coste real de VRAM lo determina el modelo base Krea-2: en fp8 se sitúa en el rango de las GPUs de 16–24 GB; en int8, similar; en precisión completa requiere GPUs profesionales.
- GPU recomendadas: RTX 4090 (24 GB) para Turbo fp8 a 960×1280; A100 40/80 GB o H100 para lotes mayores o Raw en precisión alta.
- Cabe en GPUs de consumo de gama alta (RTX 4090, 4080 con cuantización agresiva); en GPUs de 8–12 GB requerirá cuantizaciones adicionales del base no documentadas en la información disponible.
- Opciones de despliegue: `diffusers` (librería declarada), con soporte habitual de ComfyUI y de los runners de Hugging Face Spaces; no se confirma compatibilidad con llama.cpp/Ollama (no aplica a difusión).
- Latencia y throughput: no disponibles. Con Turbo fp8 a 8 pasos la generación es rápida por diseño del checkpoint base, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Contexto / resolución | Disponibilidad |
|---|---|---|---|---|---|
| GirlsLike-Krea2 | LoKR de identidad | Krea-2 Raw / Turbo | Apache 2.0 | 960×1280 recomendado | Hugging Face (diffusers) |
| LoRA de identidad sobre Flux | LoRA de identidad | Flux.1 | depende del autor del adaptador | variable | Hugging Face / Civitai |
| LoRA de identidad sobre SDXL | LoRA de identidad | SDXL | depende del autor | 1024×1024 típico | Hugging Face / Civitai |

La comparación cuantitativa de parámetros, contexto y rendimiento no está disponible en la información proporcionada. La diferencia cualitativa principal es que este adaptador se apoya en Krea-2, un base más reciente que Flux o SDXL, y que el autor reporta mejor comprensión del chino que la serie Flux, aunque con errores semánticos persistentes.

## Limitaciones y advertencias

- El propio autor califica el proyecto como prueba personal: "solo representa el gusto personal y los resultados de entrenamiento del autor", y los resultados generados son solo para test.
- Uso prohibido explícitamente por el autor para suplantación de identidad, engaño u otros fines inapropiados. La licencia Apache 2.0 no exime de las obligaciones legales sobre derechos de imagen de las personas representadas.
- Riesgo elevado de suplantación: se generan retratos de personas reales identificables a partir de su nombre, lo que exige controles de uso en cualquier despliegue público.
- Degradación de la similitud en planos lejanos y a 1 MP; mejora al subir resolución, pero no se garantiza consistencia.
- Deformación facial con fuerza del adaptador superior a 2.0.
- Comprensión limitada del chino: el autor documenta confusiones semánticas (melocotón dibujado como manzana), por lo que los prompts en inglés son la opción recomendada.
- No se documentan sesgos demográficos medidos ni evaluaciones de robustez; el dataset de entrenamiento no es público.
- El repositorio agrupa muchas identidades en un solo paquete de 6,9 GB, lo que complica el despliegue selectivo si solo se necesita un adaptador.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifmylove2011/girlslike-krea2
- Modelo base Krea-2 Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea-2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Galería de abreviaturas de identidades (Space): https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Fuente de prompts de ejemplo (Civitai): https://civitai.com/models/2231696
