# ifmylove2011/girlslike-krea2

## Resumen

GirlsLike-Krea2 es un adaptador LoRA/LoKR de bajo rango para generación de imágenes texto-a-imagen, entrenado por el usuario ifmylove2011 sobre los modelos base Krea-2-Raw y Krea-2-Turbo. El adaptador está diseñado para reproducir el aspecto y la identidad de una serie de personas concretas mediante palabras de activación (trigger words), y se distribuye en formato compatible con la librería diffusers. Es un modelo de nicho, orientado a experimentación estética personal y no a uso generalista.

El repositorio ocupa 7,1 GB e incluye los pesos del adaptador junto con una galería de imágenes de ejemplo generadas con el modelo base Krea-2-Turbo en fp8. La model card describe el entrenamiento con LoKR de rango completo, una elección que el autor justifica por su equilibrio entre generalización, detalle y similitud cuando el material de entrenamiento no es de alta calidad. La licencia declarada es Apache 2.0.

La relevancia de este adaptador es limitada fuera de su nicho: no es un modelo de lenguaje ni un modelo fundacional, sino un ajuste fino de bajo rango sobre un modelo de difusión. Su interés práctico reside en servir como ejemplo de flujo de trabajo LoRA/LoKR sobre Krea-2 y en la documentación de parámetros de inferencia que aporta el autor (pasos, sampler, cfg, resolución).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/LoKR de bajo rango sobre modelo de difusión Krea-2 |
| Parametros totales | no disponible (adaptador de bajo rango; el repo pesa 7,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible (el adaptador se usa junto a Krea-2-Turbo en fp8 según los ejemplos) |
| Idiomas soportados | no disponible (prompts en inglés recomendados; chino con resultados variables) |
| Licencia | Apache 2.0 |
| Formato de pesos | compatible con diffusers (safetensors presumiblemente; no confirmado) |

## Arquitectura y entrenamiento

El adaptador se entrena como LoKR de rango completo sobre los modelos Krea-2-Raw y Krea-2-Turbo, que son modelos de difusión texto-a-imagen. El autor indica que probó distintas configuraciones y optó por LoKR de rango completo por su equilibrio entre generalización, detalle y similitud, especialmente útil cuando el material de entrenamiento no es de alta calidad. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que no aplican a un adaptador de difusión.

La model card menciona que el adaptador funciona tanto sobre Krea-2-Raw como sobre Krea-2-Turbo, con una intensidad recomendada de 0,8 a 1,5; por encima de 2,0 la cara empieza a deformarse. La similitud es aceptable en planos medios y cercanos, pero empeora en planos lejanos y a 1 MP, mejorando al aumentar la resolución. Los ejemplos se generaron con Krea-2-Turbo en fp8, 8 pasos, sampler euler con beta/beta57, cfg=1, peso LoRA 1,0 y resolución 960x1280.

## Capacidades

- Generación de imágenes texto-a-imagen de personas concretas mediante palabras de activación (trigger words), generalmente en chino, y en algunos casos en inglés.
- Reproducción de identidad y aspecto en planos medios y cercanos; el rendimiento decae en planos lejanos.
- Compatibilidad con los modelos base Krea-2-Raw y Krea-2-Turbo.
- Ajuste de intensidad del adaptador entre 0,8 y 1,5 para controlar la fidelidad frente a la flexibilidad creativa.
- Seguimiento de prompts en inglés con mejor resultado que en chino; ciertos conceptos propios del chino pueden funcionar mejor en ese idioma.
- Integración con flujos de trabajo de diffusers y con la galería de ejemplos del autor, que incluye prompts y parámetros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto; es exclusivamente un adaptador de imagen.

## Casos de uso

- Experimentación estética personal: el adaptador permite generar retratos de las personas de la serie GirlsLike con parámetros documentados (8 pasos, cfg=1, resolución 960x1280) para explorar variaciones de estilo.
- Pruebas de flujo LoRA/LoKR sobre Krea-2: sirve como referencia para desarrolladores que quieran replicar el entrenamiento de un adaptador de identidad sobre un modelo de difusión moderno.
- Generación de imágenes de referencia para guiones gráficos o moodboards: con planos medios y cercanos, el adaptador mantiene la similitud y puede usarse para previsualizar personajes.
- Investigación sobre sesgos y fidelidad de adaptadores de identidad: al documentar el autor los límites de similitud según plano y resolución, es útil para estudiar la degradación de la identidad en función de la escala.
- Docencia sobre difusión y ajuste fino: el repositorio incluye prompts y parámetros de inferencia que sirven como ejemplo práctico en cursos de generación de imágenes.
- Integración en pipelines de diffusers para pruebas automatizadas: el adaptador puede cargarse en scripts de generación por lotes para comparar intensidades y resoluciones.
- Evaluación de la comprensión multilingüe de Krea-2: la model card documenta que el chino funciona peor que el inglés y que conceptos como "melocotón" se dibujan como manzana, lo que permite estudiar las limitaciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre Krea-2-Turbo en fp8, los requisitos son los del modelo base, no los del adaptador (7,1 GB de repo incluyen pesos y ejemplos).
- GPU recomendadas: no disponible; los ejemplos se generaron con Krea-2-Turbo en fp8, lo que sugiere GPUs con suficiente VRAM para el modelo base cuantizado.
- ¿Cabe en GPU de consumo? no disponible; depende del modelo base y de la cuantización empleada.
- Opciones de despliegue: diffusers (librería declarada en el repo); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles; los ejemplos usan 8 pasos con sampler euler y cfg=1, lo que reduce el coste frente a configuraciones con más pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GirlsLike-Krea2 | LoRA/LoKR sobre Krea-2 | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Krea-2-Raw / Krea-2-Turbo | Modelo de difusión base | no disponible | no aplica | no disponible | Hugging Face (krea) |
| Otros adaptadores GirlsLike | LoRA/LoKR sobre distintos modelos base | no disponible | no aplica | no disponible | Hugging Face (ifmylove2011) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La similitud de identidad es aceptable en planos medios y cercanos, pero deficiente en planos lejanos y a 1 MP; mejora al aumentar la resolución.
- Con intensidad superior a 2,0 la cara empieza a deformarse; el rango recomendado es 0,8 a 1,5.
- El modelo base Krea-2 comprende peor el chino que el inglés; conceptos como "melocotón" pueden dibujarse como manzana.
- Requiere palabras de activación (trigger words) para generar a la persona correcta; sin ellas no se obtiene la identidad deseada.
- Riesgo de alucinación visual y de artefactos en planos lejanos o resoluciones bajas.
- La licencia Apache 2.0 se declara en el repo, pero el uso comercial debe verificarse también con la licencia del modelo base Krea-2.
- Uso previsto exclusivamente para pruebas; el autor prohíbe expresamente su uso para suplantación, engaño u otros fines inapropiados.
- No es un modelo de lenguaje: no soporta texto, código, razonamiento ni tool calling.

## Enlaces

- [Hugging Face: ifmylove2011/girlslike-krea2](https://huggingface.co/ifmylove2011/girlslike-krea2)
- [Galería GirlsLike LoRA (Space)](https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py)
- [Civitai: 15000+写真 & 自拍通配符](https://civitai.com/models/2231696)
