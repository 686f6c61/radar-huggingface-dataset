# JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen

## Resumen

FLUX.2-klein-4B-EDA-Silkscreen es una distribución empaquetada por JasonYANG170 que adapta FLUX.2 Klein 4B a la generación de serigrafía en color (silkscreen) para placas de circuito impreso en EasyEDA Pro (JLCEDA). El sistema recibe la geometría de la placa (contorno, pads, taladros y posición de componentes) y produce una PNG transparente alineada con el contorno, lista para importarse en la capa de serigrafía superior. Incluye un modelo de composición propio (regresión ridge de 91 pesos) que predice la visibilidad del motivo en cada posición según el área imprimible en 12 ventanas.

El repositorio no es un modelo único: agrupa FLUX.2 Klein 4B en Q4_K_M (3.875.544.576 parámetros), Qwen3-4B en Q4_K_M para codificar prompts (4.022.468.096 parámetros) y el VAE de FLUX.2 (84.046.372 parámetros), con un total aproximado de 7,982B elementos de tensor y 5,5 GB de repositorio. Además incluye scripts de inferencia, interfaz de escritorio en Windows, conversión de Gerber y validación de PNG.

Es relevante porque cubre un nicho muy concreto de fabricación electrónica: la serigrafía en color de PCB es un proceso emergente en JLCEDA y no existe un flujo estándar para generar arte alineado con la geometría de la placa. La propuesta resuelve el problema de la alineación y el respeto a las zonas no imprimibles (pads, taladros, componentes) mediante procesamiento geométrico previo y un modelo de composición entrenado con 320 placas sintéticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión text-to-image (FLUX.2 Klein 4B) con VAE FLUX.2, encoder de texto Qwen3-4B y regresión ridge (91 pesos) para composición |
| Parametros totales | 3.875.544.576 (FLUX.2 Klein 4B); 7.982.059.135 sumando Qwen3-4B, VAE y modelos auxiliares |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) para FLUX.2 Klein y Qwen3; ONNX para el modelo de composición |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | GGUF, safetensors (VAE), NPZ (modelo de composición), ONNX (exportación de composición) |

## Arquitectura y entrenamiento

El sistema combina tres bloques. El generador de imagen es FLUX.2 Klein 4B, un modelo de difusión text-to-image distribuido en GGUF Q4_K_M por unsloth; el encoder de texto es Qwen3-4B (también Q4_K_M); y el decodificador de imágenes es el VAE de FLUX.2. A esto se suma un modelo de composición propio: una regresión ridge con 91 pesos que, a partir de la fracción de área imprimible en 12 ventanas multiescala, predice la visibilidad del motivo principal en cada posición de la placa.

El modelo de composición se entrenó con 320 placas sintéticas y 102.400 puntos de muestreo, con 80 placas adicionales reservadas para test. No se realizó fine-tuning de estilo PCB sobre FLUX.2 Klein ni sobre Qwen3: se usan pesos preentrenados y la adaptación al dominio se resuelve por composición geométrica y recorte/encuadre posterior. El pipeline contempla además presets fijos (beast, tape) que leen coordenadas directamente sin pasar por el modelo de composición, y presets con generación (jade, mountains, orbit, ocean).

## Capacidades

- Generación text-to-image de ilustraciones e imágenes de fondo orientadas a serigrafía de PCB.
- Generación de serigrafía a partir de geometría de placa: contorno, pads, taladros y posición de componentes.
- Modelo de composición que puntúa la visibilidad del motivo en distintas posiciones y sugiere la ubicación óptima.
- Presets temáticos con anclaje a entidades de la placa (taladros como ojos, pads como dientes o corona, tornillos como bobinas).
- Soporte de prompts en chino para personalizar la generación.
- Conversión de Gerber ZIP (capas GKO, GTS, GTO, GTA y DRL) a JSON de placa.
- Validación de PNG de salida mediante `pcb_silk.check_png` con distancias mínimas a objetos de la placa.
- Salidas múltiples: `import.png` (transparente, para EasyEDA), `preview.png` (vista de placa desnuda), `assembly.png` (montaje esquemático), `board.json` y `report.json`.
- Backends alternativos: NumPy, ONNX Runtime, OpenVINO IR (Intel NPU/GPU/CPU) y RKNN/RKLLM (RK3576, RK3588).
- No dispone de tool calling, agentes ni capacidades de visión o audio.

## Casos de uso

- Serigrafía personalizada de placas en EasyEDA Pro: a partir del Gerber exportado se genera `import.png` alineado al contorno y se coloca en la capa superior de serigrafía con la opción de imagen original, respetando las zonas no imprimibles detectadas por el modelo de composición.
- Prototipado rápido de placas con identidad visual: usar presets como `beast` o `tape` para obtener arte reproducible (mismo seed, misma placa) sin necesidad de prompts, útil en series cortas o proyectos educativos.
- Ilustración completa de placa con motivos generados: los presets `mountains`, `orbit` u `ocean` generan una imagen de fondo y el modelo de composición sugiere dónde colocar el motivo principal para maximizar la visibilidad sobre la superficie imprimible.
- Aplicación de arte existente sobre una placa concreta: `--art examples/scene.png` permite reutilizar una ilustración ya creada y reencuadrarla automáticamente para que los detalles caigan en zonas imprimibles, sin descargar FLUX.
- Verificación previa a fabricación: `pcb_silk.check_png` recalcula las distancias mínimas a pads, taladros y componentes, reduciendo el riesgo de que la serigrafía invada zonas prohibidas antes de lanzar el pedido a JLC.
- Despliegue en placa ARM64 o en equipos Intel con NPU: las variantes RKNN/RKLLM y OpenVINO permiten ejecutar la composición y el recorte en hardware embebido, útil en entornos de laboratorio sin GPU dedicada.
- Automatización de un flujo CI interno de generación de arte para placas de demostración, usando las utilidades de línea de comandos y los ficheros `report.json` como salida estructurada.

## Benchmarks y rendimiento

Los benchmarks publicados se refieren únicamente al modelo de composición (regresión ridge), no a métricas de calidad de imagen.

| Métrica (modelo de composición) | Baseline de ventana única | Modelo de composición |
|---|---:|---:|
| Error absoluto medio en predicción de visibilidad (↓) | 0,04030 | 0,00604 |
| Puntuación objetivo sintética en posición recomendada (↑) | 0,87397 | 0,95340 |
| Diferencia respecto a la posición óptima en la placa (↓) | 0,08470 | 0,00526 |

Además, `evaluation.json` registra una comprobación independiente de lectura de 6/6 PNG sobre la misma placa de ejemplo, todos con la misma máscara de transparencia. El autor indica explícitamente que estas cifras miden comportamiento geométrico y no evalúan estética de la ilustración ni resultado de impresión física. No se han publicado resultados de benchmarks de generación de imagen (MMLU, HumanEval, FID, CLIP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio indica que los tres grupos de pesos suman unos 5,27 GB en disco; el consumo en ejecución será mayor al incluir activaciones del pipeline de difusión.
- Discos: 5,5 GB para el repositorio y espacio adicional para descomprimir el entorno portátil de Windows en el primer arranque.
- GPU recomendadas: no disponibles; el README menciona Vulkan como backend opcional para Windows y CPU como fallback (`--backend cpu`). Las variantes específicas apuntan a Intel AI Boost NPU / iGPU / CPU (OpenVINO IR) y a Rockchip RK3576 y RK3588 (RKNN/RKLLM).
- Cabe en GPU de consumo: no se especifica; los presets `beast` y `tape` funcionan solo con CPU tras instalar dependencias (sin descargar pesos de FLUX).
- Opciones de despliegue: script portátil de Windows (`start.cmd`, `启动彩印.cmd`), entorno Python 3.12+ con `requirements.txt`, ONNX Runtime para el modelo de composición, OpenVINO para Intel y RKNN/RKLLM para Rockchip. No se documenta despliegue con vLLM, llama.cpp, Ollama o TGI porque el pipeline no es de generación de texto puro.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se documentan comparativas frente a otros modelos de serigrafía para PCB ni frente a otras distribuciones de FLUX.2 Klein 4B. Como referencias del propio ecosistema, existen las variantes del mismo autor para Intel NPU y para Rockchip RKNN/RKLLM, pero no se ofrecen métricas comparativas entre ellas más allá de los ficheros de métricas por dispositivo.

## Limitaciones y advertencias

- Cobertura de placa limitada: solo se admite la cara superior de una placa individual; no hay soporte documentado para placas de doble cara, paneles de varias placas o ensamblajes.
- Límite de tamaño de fichero Gerber: los ficheros deben ser inferiores a 2.000.000 bytes.
- Distancias por defecto: margen de 0,40 mm desde el borde de la placa y expansión de 0,35 mm en zonas prohibidas; son valores configurables, pero el autor advierte de que la validación solo cubre los objetos registrados en el JSON de placa y no garantiza el cumplimiento de las reglas de fabricación del pedido.
- Idioma: la model card está en chino y el pipeline se ha diseñado y probado con prompts en chino; el comportamiento con prompts en castellano o inglés no está documentado.
- Calidad estética no evaluada: los benchmarks miden geometría y visibilidad, no la calidad de la ilustración ni el resultado real tras la impresión.
- Licencia: no disponible en la información proporcionada; es necesario revisar `licenses/` en el repositorio antes de cualquier uso comercial, ya que hay varias licencias implicadas (FLUX.2 Klein 4B, Qwen3-4B, VAE).
- Dependencias de plataforma: el paquete listo para usar es Windows x64; en Linux ARM64 hay que construir el ejecutable de CPU seguido de la documentación.
- Riesgo de alucinación visual: al ser un modelo de difusión text-to-image, la ilustración generada puede no corresponderse con la placa ni respetar la semántica de los componentes; el recorte y la máscara de transparencia mitigan pero no eliminan este riesgo.
- Sesgos: no documentados en la información disponible.
- El modelo de composición solo dispone de 91 pesos y se entrenó con placas sintéticas; su generalización a geometrías reales muy distintas de las de entrenamiento no está validada más allá de las 80 placas de test.
- No se publica información sobre latencia, VRAM ni throughput, por lo que las decisiones de despliegue en producción requieren medición propia.

## Enlaces

- Repositorio principal (versión general): https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen
- Variante Intel NPU: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU
- Variante Rockchip RKNN/RKLLM: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM
- FLUX.2 Klein 4B GGUF (unsloth): https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF
- Qwen3-4B GGUF: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- FLUX.2 Klein 4B (black-forest-labs): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Documentación de importación de imágenes en JLCEDA: https://prodocs.lceda.cn/cn/pcb/place-image/
- Documentación de serigrafía en color en JLCEDA: https://prodocs.lceda.cn/cn/pcb/other-draw-colorful-silkscreen/
