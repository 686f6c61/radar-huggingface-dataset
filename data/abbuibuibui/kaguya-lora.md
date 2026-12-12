# abbuibuibui/kaguya-Lora

## Resumen

kaguya-Lora es un LoRA de personaje no oficial para **Kaguya Shinomiya**, protagonista del manga y anime *Kaguya-sama: Love is War*. Lo desarrolla el usuario de Hugging Face `abbuibuibui` y está entrenado sobre el modelo base **waiIllustriousSDXL v17**, una variante de SDXL orientada a ilustración anime dentro de la familia Illustrious/NoobAI. El repositorio contiene tres linajes distintos de LoRA (raíz para WAI/Illustrious, `autism_pony/` para AutismMix Pony y `moss/` para MOSS-Image), cada uno con su propio modelo base y prompts incompatibles entre sí.

El objetivo es capturar la identidad visual del personaje (pelo negro largo, ojos rojos) y dos conjuntos de vestuario etiquetados (`kaguya_school_uniform` y `kaguya_casual`) para su uso en pipelines de generación de imagen con diffusers. El autor publica los pesos de las siete épocas de entrenamiento y recomienda la época **E5** con fuerza **0.8** como configuración por defecto, respaldada por una evaluación comparativa propia de 108 imágenes.

Es relevante ahora porque los LoRA de personaje sobre SDXL/Illustrious son el mecanismo estándar para personalización barata en flujos de generación de anime, y este repositorio destaca por documentar de forma inusualmente detallada el proceso de selección de época y fuerza, incluyendo matrices de evaluación públicas y hashes de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet y ambos text encoders de SDXL |
| Parametros totales | no disponible (rango de red dim 32, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en bf16 durante entrenamiento |
| Idiomas soportados | en, zh (etiquetas de la model card y del dataset) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |
| Modelo base | waiIllustriousSDXL-v17 (`waiIllustriousSDXL_v170`) |
| Tamano del repositorio | 6,3 GB |
| Epocas publicadas | E1 a E7 (E5 recomendada) |
| Resolucion recomendada | 832x1216 |
| Descargas | 274 |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 con alpha 16, aplicado sobre el UNet y los dos text encoders de SDXL. El entrenamiento se realizó con AdamW de 8 bits, precisión bf16 y atención SDPA. El dataset consta de **42 imágenes** (34 con la etiqueta `kaguya_school_uniform` y 8 con `kaguya_casual`), con 3 repeticiones por imagen, 7 épocas y un total de **882 pasos**. Las leyendas se generaron con `keep_tokens = 2` y `shuffle_caption = true`. El registro de entrenamiento no imprime la tasa de aprendizaje, por lo que el autor no la declara.

La innovación metodológica destacable no está en la arquitectura sino en el proceso de selección: una primera ronda evaluó E1–E7 a fuerza 0.8 sobre un retrato y un cuerpo completo escolar (14 imágenes), descartando E3 por un resalte de luz duro en el retrato y E1 por mangas claras en el uniforme. Solo E1, E5 y E7 pasaron a una matriz de fuerza que generó 9 escenas a 0.4, 0.6, 0.8 y 1.0 (108 imágenes), cubriendo frontal, tres cuartos, perfil, cuerpo completo escolar, cuerpo completo casual, sentada, calle nocturna, sin palabras de ropa y sin trigger. E5 a 0.8 fue la configuración con mejor equilibrio entre rostro simétrico y uniforme negro.

## Capacidades

- Generación de imágenes de personaje con identidad consistente de Kaguya Shinomiya mediante el token `kaguya_shinomiya`.
- Control de vestuario mediante tokens dedicados: `kaguya_school_uniform` (vestido negro, cuello blanco, cinta roja) y `kaguya_casual` (limitado, solo 8 imágenes de entrenamiento).
- Composición multiángulo: frontal, tres cuartos, perfil, cuerpo completo y planos nocturnos.
- Integración con prompts de estilo anime típicos de Illustrious/NoobAI (etiquetas como `masterpiece`, `best quality`, `absurdres`, `anime screencap`).
- Funciona con fuerza ajustable; a 0.6 ya identifica al personaje y a 1.0 sobreajusta.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un adaptador de difusión.
- Capacidades multilingües limitadas a prompts en inglés y chino según la metadata.

## Casos de uso

- **Generación de fan art de personaje**: usar E5 a 0.8 con el prompt de ejemplo de la model card para producir retratos consistentes de Kaguya en estilo anime, aprovechando que el autor publica ajustes exactos (Euler a, 28 pasos, CFG 4.5, CLIP skip 2, 832x1216).
- **Ilustración de escenas escolares**: el token `kaguya_school_uniform` reproduce el vestido negro con cuello blanco y cinta roja, adecuado para viñetas o ilustraciones de temática académica.
- **Pruebas de composición multiángulo**: la matriz de evaluación del repositorio demuestra que el LoRA mantiene la identidad en vistas frontal, tres cuartos y perfil, útil para hojas de personaje o referencias de modelado.
- **Comparación de épocas en investigación de LoRA**: el repositorio conserva E1–E7 con hashes y matrices de evaluación, lo que permite estudiar el efecto del sobreajuste por época y fuerza en un caso documentado.
- **Prototipado rápido de personajes en pipelines diffusers**: al ser un safetensors compatible con la librería diffusers, se puede cargar junto al base waiIllustriousSDXL v17 en scripts de generación por lotes.
- **Escenas nocturnas y de ambiente urbano**: la model card documenta que la escena de calle nocturna conserva el vestido negro, cuello blanco y lazo rojo, útil para ilustraciones con iluminación de neón.
- **Generación sin token de vestuario**: el token de identidad por sí solo tiende al uniforme escolar, lo que simplifica prompts cuando se busca el atuendo canónico sin especificarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud facial) en la información disponible. El autor aporta únicamente evaluación cualitativa mediante matrices de imágenes comparativas por época y fuerza, sin métricas numéricas.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Al ser un LoRA sobre SDXL, el requisito lo marca el modelo base; el adaptador añade una sobrecarga mínima (rango 32 sobre UNet y text encoders).
- **GPU recomendadas**: no especificadas por el autor. Por el modelo base SDXL, cabe esperar GPUs con al menos 8–12 GB de VRAM en precisión reducida, aunque este dato no está confirmado en la información proporcionada.
- **Consumer GPU**: no disponible; la model card no documenta pruebas en GPU de consumo.
- **Opciones de despliegue**: librería `diffusers` (declarada en la metadata). El autor no menciona ComfyUI, Automatic1111, vLLM, llama.cpp ni TGI; estos últimos no aplican a un modelo de difusión.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- **Licencia**: CreativeML OpenRAIL-M impone restricciones de uso; conviene revisar sus cláusulas de uso aceptable antes de un despliegue comercial.
- **Derechos del personaje**: es una obra derivada no oficial; los derechos sobre Kaguya Shinomiya pertenecen a Aka Akasaka / Shueisha, lo que limita el uso comercial del personaje.
- **Sobreajuste**: a fuerza 1.0 el modelo desvía los rostros y bloquea las manos; el autor recomienda no superar 0.8.
- **Artefactos en épocas alternativas**: E3 presenta un resalte de luz duro en el retrato y E1 tiende a mangas claras en el uniforme escolar.
- **Token `kaguya_casual` débil**: solo 8 imágenes de entrenamiento; no cambia el atuendo en cuerpos completos de pie y solo funciona de forma fiable en poses sentadas.
- **Aparición temprana de la cinta roja**: desde fuerza 0.6 algunos prompts colocan una cinta roja detrás del pelo, incluso sin pedirla.
- **Riesgo de mezcla de linajes**: el repositorio contiene tres familias (WAI/Illustrious, AutismMix Pony y MOSS-Image); mezclar sus modelos base o prompts produce resultados incorrectos.
- **Idioma**: los prompts deben formularse en inglés o chino; no hay soporte documentado para castellano.
- **Alucinación y sesgos**: no aplica el concepto de alucinación textual, pero el modelo puede generar anatomía incorrecta (manos, dedos), como refleja el prompt negativo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/kaguya-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/kaguya-Dataset
- README en chino: https://huggingface.co/abbuibuibui/kaguya-Lora/blob/main/README_zh.md
- Registro de evaluación (chino): https://huggingface.co/abbuibuibui/kaguya-Lora/blob/main/evaluation/横向测评记录.md
- Modelo base waiIllustriousSDXL v17: no disponible como enlace en la información proporcionada
