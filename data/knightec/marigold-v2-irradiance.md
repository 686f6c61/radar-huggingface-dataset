# KnighTec/marigold-v2-irradiance

## Resumen

Marigold V2 Irradiance es un modelo de descomposición intrínseca de imágenes que estima la irradiancia difusa (la iluminación que incide sobre las superficies visibles) a partir de una única fotografía RGB. Lo desarrolla KnighTec como una extensión independiente del proyecto Marigold V2 de Huawei Bayer Lab, y se distribuye como un adaptador LoRA y un decodificador VAE entrenados sobre el modelo base Qwen/Qwen-Image-Edit-2509.

El modelo predice irradiancia difusa con tone mapping en RGB lineal (primarios Rec. 709, rango [0, 1]), preservando sombreado, sombras y luz coloreada mientras suprime el color de la superficie. Se entrenó con escenas interiores sintéticas del dataset Hypersim, emparejando color HDR con el pase de iluminación difusa del renderizador y aplicando tone mapping Khronos PBR Neutral a resolución nativa de 1.024 × 768.

Es relevante porque cubre una tarea complementaria al albedo dentro de la descomposición intrínseca (el albedo describe la reflectancia difusa de la superficie; este checkpoint predice la iluminación sobre ella), y lo hace reutilizando un backbone de difusión grande con un LoRA de rango 128, lo que reduce el coste de entrenamiento frente a ajustar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion basado en transformer (Qwen-Image-Edit-2509) con LoRA de rango 128 y decodificador VAE entrenable |
| Parametros totales | No disponible (el repositorio ocupa 1,9 GB y contiene pesos LoRA, VAE decoder y embeddings de prompt; el backbone Qwen se descarga aparte) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; la inferencia documentada usa backbone BF16 |
| Idiomas soportados | No disponible (modelo de imagen; usa un prompt fijo de albedo) |
| Licencia | Apache 2.0 (pesos de irradiancia); el modelo base Qwen-Image-Edit-2509 conserva su propia licencia |
| Formato de pesos | No disponible de forma explícita; el repositorio incluye directorios `irradiance/*` y `qwen_text_embeddings/*` descargables con `hf download` |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen-Image-Edit-2509, un modelo de edición de imagen basado en difusión con backbone transformer. KnighTec añade un LoRA de rango 128 y entrena el decodificador VAE, manteniendo congelado el transformer en BF16 (en lugar del backbone cuantizado a 4 bits de la receta original de albedo). Durante el entrenamiento se compilan los bloques del transformer y el VAE con `torch.compile` y se desactiva el gradient checkpointing. Se conserva el prompt fijo de albedo y un calendario de 30.000 pasos.

Los datos provienen de Hypersim: el constructor de dataset empareja el color HDR con el pase de iluminación difusa del renderizador, aplica tone mapping Khronos PBR Neutral a ambos y mantiene la resolución nativa de 1.024 × 768 (frente a 768 × 576 de la receta upstream de albedo). La inferencia se ejecuta a la resolución de entrada redondeada a múltiplos de 16, y el script produce arrays float32 (3 × alto × ancho) además de previsualizaciones PNG. No se documenta el uso de RLHF ni DPO, ni el número exacto de tokens o imágenes de entrenamiento.

## Capacidades

- Estimación de irradiancia difusa a partir de una sola fotografía RGB.
- Predicción de mapas de iluminación en RGB lineal con tone mapping (primarios Rec. 709, rango [0, 1]).
- Preservación de sombreado, sombras y luz coloreada, suprimiendo el color de la superficie.
- Salida en arrays float32 aptos para flujos de trabajo en RGB lineal, más previsualizaciones PNG.
- Inferencia a resolución variable (redondeada a múltiplos de 16) o a tamaño fijo mediante `--width` y `--height`.
- Modo de modalidad seleccionable mediante `--modality irradiance`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión general ni multilingüismo.

## Casos de uso

- Reiluminación y composición: usar el mapa de irradiancia predicho como guía para reiluminar objetos insertados en una fotografía, de modo que la iluminación sintética coincida con la escena real.
- Descomposición intrínseca completa: combinar este checkpoint con un modelo de albedo (como la receta upstream de Marigold V2) para separar reflectancia e iluminación, útil en pipelines de edición y retoque.
- Aumento de datos para visión por computador: generar pares fotografía/irradiancia en RGB lineal para entrenar modelos de estimación de iluminación o de relighting.
- Efectos visuales y postproducción: extraer la iluminación difusa de planos para aplicar correcciones de color o cambios de ambiente coherentes con las sombras originales.
- Análisis de escenas interiores: estudiar la distribución de luz natural y artificial en interiores (ventanas, lámparas) a partir de fotografías, aprovechando el entrenamiento en Hypersim.
- Investigación en visión por computador: evaluar métodos de descomposición intrínseca con un checkpoint reproducible (commit fijado, configuración de entrenamiento pública y semilla de inferencia).
- Prototipado de herramientas de edición: integrar la predicción de irradiancia en un editor que ajuste la iluminación de una imagen manteniendo el color de los materiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU CUDA con memoria suficiente para el backbone BF16 de Qwen-Image-Edit-2509 (el repositorio no especifica la VRAM exacta; el backbone se descarga aparte y el repo de irradiancia ocupa 1,9 GB).
- No se documentan GPU concretas recomendadas (A100, H100, RTX 4090, etc.).
- No se indica si cabe en GPU de consumo; la necesidad de BF16 y `torch.compile` sugiere hardware con VRAM amplia, pero no hay cifras confirmadas.
- Despliegue mediante el repositorio `sven-luepke/marigold-v2` (script `scripts/infer.py`), con entorno conda (`setup/setup_env.sh`) y descarga de pesos con `hf download`.
- DINOv3 solo es necesario para entrenamiento o para calcular la pérdida perceptual, no para inferencia.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marigold V2 Irradiance (este) | No disponible (LoRA rango 128 + VAE decoder sobre Qwen-Image-Edit-2509) | No aplica (imagen) | Irradiancia difusa desde una imagen RGB | Apache 2.0 (base con licencia propia) | Hugging Face, repo de KnighTec |
| Marigold V2 (upstream, receta albedo) | No disponible | No aplica (imagen) | Albedo (reflectancia difusa) | Apache 2.0 | Hugging Face, huawei-bayerlab/marigold-v2-0 |
| Qwen/Qwen-Image-Edit-2509 | No disponible | No aplica (imagen) | Edición de imagen genérica | Licencia propia de Qwen | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con escenas interiores sintéticas de Hypersim; el rendimiento en exteriores o escenas reales no está documentado.
- La salida es irradiancia con tone mapping en RGB lineal; para visualizarla en un visor sRGB hay que aplicar la curva de transferencia sRGB una sola vez. Los PNG de previsualización redondean a 8 bits sin codificación sRGB.
- Requiere descargar por separado el backbone Qwen-Image-Edit-2509, con su propia licencia, además de los pesos de irradiancia.
- El modelo base Qwen-Image-Edit-2509 no se distribuye bajo Apache 2.0; las restricciones de uso comercial del conjunto dependen de ambas licencias.
- No se documentan sesgos, tasas de alucinación ni evaluación cuantitativa; al ser un modelo de regresión de imagen, los errores se manifiestan como mapas de iluminación imprecisos, no como texto inventado.
- El prompt es fijo (el de albedo) y no se documenta sensibilidad a variaciones del prompt.
- No hay información sobre cuantización ni sobre despliegue en GPU de consumo.
- Las fotografías de ejemplo y sus imágenes derivadas conservan sus licencias originales (CC BY 2.0, CC BY-SA 4.0), distintas de la licencia del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/KnighTec/marigold-v2-irradiance
- Repositorio GitHub del fork: https://github.com/sven-luepke/marigold-v2
- Configuración de entrenamiento: https://github.com/sven-luepke/marigold-v2/blob/37ad9a30a28d55f0c8ac4b5dbf82d169fa000853/marigoldv2/experiments/qwen_irradiance/training_irradiance.yaml
- Marigold V2 upstream (Huawei Bayer Lab): https://github.com/huawei-bayerlab/marigold-v2
- Receta upstream de albedo: https://github.com/huawei-bayerlab/marigold-v2/tree/9926d93b0780de5f64bee20895b25a56a98ffbf8/marigoldv2/experiments/20260803_qwen_albedo
- Constructor de dataset Hypersim irradiance: https://github.com/sven-luepke/marigold-v2/tree/37ad9a30a28d55f0c8ac4b5dbf82d169fa000853/scripts/hypersim_irradiance
- Modelo base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Licencia del modelo: https://huggingface.co/KnighTec/marigold-v2-irradiance/blob/main/LICENSE
- Marigold V2 original en Hugging Face: https://huggingface.co/huawei-bayerlab/marigold-v2-0
