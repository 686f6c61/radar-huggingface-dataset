# exla-ai/offstage-macos-cua-v2-8b-mlx-8bit

## Resumen

Offstage macOS CUA v2 es un modelo de visión-lenguaje especializado en *GUI grounding* sobre macOS, es decir, en localizar elementos de interfaz (botones, menús, campos de texto) a partir de una captura de pantalla y una instrucción en lenguaje natural, devolviendo coordenadas normalizadas. Lo desarrolla exla-ai (offstage cloud) como un ajuste fino del modelo base mPLUG/GUI-Owl-1.5-8B-Instruct, que emplea la arquitectura qwen3_vl con torre de visión conservada en BF16. Esta versión concreta se distribuye cuantizada a 8 bits en formato MLX, pensada para ejecutarse en Apple Silicon.

El modelo resuelve el problema del *computer use* local en equipos Mac: permite que un agente controle aplicaciones de escritorio sin enviar capturas de pantalla a la nube. Con 8.767 millones de parámetros y un peso de repositorio de 9,9 GB, está entrenado sobre 2.382 ejemplos con fuga cero respecto a los conjuntos de evaluación, e incorpora 450 aumentos sintéticos de recorte y zoom Retina (40 %–55 %). Su relevancia actual radica en que ofrece un especialista de *grounding* estático con licencia MIT y precisión destacada en aplicaciones profesionales 5K.

La familia Offstage macOS CUA incluye también un modelo hermano de 9,4B (offstage-macos-agent-9b) que actúa como flagship en la nube, mientras que este 8,8B se orienta a pipelines locales de *grounding* en Apple Silicon. Los benchmarks publicados se han verificado sobre un Apple M5 Max con conjuntos estrictamente reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (vision-lenguaje, transformer multimodal; torre de visión en BF16) |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo parte de mPLUG/GUI-Owl-1.5-8B-Instruct, construido sobre la familia qwen3_vl: un transformer multimodal con torre de visión que procesa capturas de pantalla y un decodificador de lenguaje que genera las coordenadas del elemento objetivo. En esta versión MLX la torre de visión se conserva en BF16 mientras el resto de pesos se cuantiza a 8 bits. El ajuste fino se realizó mediante LoRA sobre las 252 capas lineales, fusionadas posteriormente en pesos independientes de 8 bits MLX (9,2 GB).

El entrenamiento empleó 2.382 ejemplos estrictamente sin fuga de datos, combinando el mix de *grounding* de macOS 27 (sft_mix_v2), 450 aumentos sintéticos de recorte y zoom Retina (40 %–55 %) y trayectorias híbridas verificadas de macOS. Se probó además un checkpoint de etapa 2 con ORPO sobre pares negativos difíciles reducidos a 640 px, que fue rechazado tras la evaluación a resolución completa: el rendimiento en macOS-Ground-27 a 1280 px cayó del 91,78 % al 52 %, por lo que los pesos publicados son exclusivamente los de la etapa SFT verificada. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- *GUI grounding* estático: localiza controles en capturas de pantalla y devuelve coordenadas en espacio normalizado 0..1000.
- Procesamiento de imágenes de alta resolución (hasta 5K) con estrategia de dos pasos de zoom (2048 px + recorte).
- Comprensión de instrucciones en lenguaje natural para identificar el elemento objetivo (image-text-to-text).
- Especialización en aplicaciones profesionales de macOS (controles nativos AppKit, Finder, herramientas de desarrollo).
- Capacidad conversacional heredada del modelo base.
- No se documenta soporte explícito de *tool calling* ni de razonamiento multi-paso autónomo; el modelo actúa como *grounder* de un sistema mayor (por ejemplo, un planificador de 27B en la configuración híbrida de dos niveles).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Automatización de control de escritorio en macOS: un agente captura la pantalla, pide al modelo las coordenadas del botón o menú objetivo y ejecuta el clic; la licencia MIT y la ejecución local evitan enviar capturas sensibles a la nube.
- Pipelines de *grounding* en Apple Silicon: integración mediante `mlx_vlm.server` en un Mac con M5 Max para resolver objetivos sobre aplicaciones 5K con latencia de aproximadamente 1,1–4,0 s según el benchmark.
- Asistencia a usuarios en aplicaciones profesionales: dado un flujo de trabajo descrito en inglés, el modelo señala el control adecuado dentro de apps nativas como Finder o herramientas de desarrollo.
- Arquitectura híbrida planificador-grounder: combinado con un modelo mayor (por ejemplo, qwen3.8-27b como planificador), alcanza 11/12 tareas en el benchmark híbrido de macOS-Bench v2, lo que lo hace útil como componente de precisión en sistemas de agentes.
- Pruebas de regresión de interfaces: verificar que los elementos de una app siguen siendo localizables tras cambios de diseño, comparando las coordenadas predichas con las esperadas.
- Investigación en *computer use*: servir como referencia de *grounding* estático con licencia permisiva para comparar estrategias de resolución, zoom y cuantización en entornos macOS.
- Despliegue de demostraciones locales: ejecutar un servidor MLX en un Mac de desarrollo para prototipar agentes de escritorio sin coste de API.

## Benchmarks y rendimiento

Resultados publicados por el autor, verificados con fuga cero sobre 586 archivos reservados y medidos en Apple M5 Max. El error L2 se expresa en espacio normalizado 0..1000 (menor es mejor).

| Benchmark | offstage-macos-cua-v2 (8,8B) | offstage-macos-cua-v1 (8,8B) | GUI-Owl-1.5-8B (stock) | offstage-macos-ground-v2 (4,4B) | qwen3.8-27b (27,8B) |
|---|---|---|---|---|---|
| macOS-Ground-27 (73 controles) | 91,78 % (L2 9,70; 1,39 s) | 90,41 % (L2 10,26) | 89,04 % (L2 22,88) | 97,26 % (L2 4,45; 0,88 s) | 100,0 % (L2 11,45; 2,79 s) |
| GUIrilla-Gold (150 apps) | 87,33 % (L2 29,17; 1,39 s) | 86,00 % (L2 27,6; 1,34 s) | no disponible | 83,33 % (L2 44,79; 0,88 s) | 88,00 % (L2 32,40; 2,35 s) |
| ScreenSpot-v2 Desktop (150) | 92,00 % (L2 38,93; 1,12 s) | 90,00 % (L2 55,5) | 82,67 % (L2 84,0) | 91,33 % (L2 36,96; 0,69 s) | no disponible |
| ScreenSpot-Pro macOS (80 apps 5K) | 68,75 % (L2 76,91; 3,96 s) | 63,75 % (L2 66,2) | 63,75 % (L2 80,1) | 62,50 % (L2 79,38; 2,50 s) | 70,00 % (L2 63,33; 8,71 s) |

En ejecución multi-paso en vivo, el modelo obtiene 11/20 (55,0 %) en Offstage macOS-Bench v1 puro por visión, con latencia media de unos 3,1 s, y 11/12 (91,7 %) en la configuración híbrida de dos niveles con qwen3.8-27b como planificador.

## Requisitos de hardware

- VRAM/unified memory: el repositorio ocupa 9,9 GB y los pesos fusionados 9,2 GB en 8 bits; se requiere al menos ese espacio de memoria unificada, con margen adicional para el contexto y la caché de visión.
- Hardware objetivo: Apple Silicon; los benchmarks se midieron en un Apple M5 Max.
- No está pensado para GPU NVIDIA ni CUDA; el formato MLX no es compatible con vLLM, TGI ni llama.cpp.
- Despliegue: `mlx-vlm>=0.8.3` mediante `python -m mlx_vlm.server`, fijando `--max-num-seqs 1` para evitar la corrupción del batching continuo de qwen3_vl en esa versión, y `--vision-cache-size 0`.
- Latencia observada: entre 0,88 s y 3,96 s por consulta de *grounding* según resolución y benchmark.
- Alternativa gestionada: la API de offstage.cloud enruta el alias `offstage/macos-cua-v2` al modelo flagship de 9,4B, a 0,10/0,30 USD por millón de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro macOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| offstage-macos-cua-v2 | 8,8B | no disponible | 68,75 % | MIT | MLX 8 bits en HF |
| offstage-macos-ground-v2 | 4,4B | no disponible | 62,50 % | MIT | HF (4,8 GB) |
| GUI-Owl-1.5-8B-Instruct | 8,8B | no disponible | 63,75 % | MIT | HF (modelo base) |
| qwen3.8-27b | 27,8B | no disponible | 70,00 % | Apache 2.0 | HF (15 GB) |
| UI-Venus-2-9B | 9B | no disponible | 65,00 % | sin licencia declarada | referencia no licenciada |

Frente al modelo base, esta versión mejora ScreenSpot-Pro macOS en 5 puntos y ScreenSpot-v2 en 9,33 puntos. Frente al 27,8B, queda 1,25 puntos por debajo en 5K pero es aproximadamente 1,7 veces más rápido y pesa menos de la mitad.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para *grounding* estático sobre macOS; no es un agente autónomo ni un planificador.
- Rendimiento limitado en navegadores: 0/4 tareas en el bloque de Chrome del benchmark en vivo.
- Idiomas: solo inglés; las instrucciones en castellano no están soportadas explícitamente.
- Riesgo de degradación por cambio de resolución: el checkpoint ORPO rechazado mostró caída del 91,78 % al 52 % al evaluar a 1280 px, lo que indica sensibilidad a la escala de entrada.
- Error de localización no nulo: L2 de 76,91 en ScreenSpot-Pro 5K, el más alto de su grupo en ese benchmark; requiere verificación posterior al clic en producción.
- Riesgo de alucinación de coordenadas cuando el elemento no existe en la captura; conviene validar contra el árbol de accesibilidad.
- Dependencia de versión de mlx-vlm: el batching continuo de qwen3_vl en 0.8.3 corrompe resultados si no se fija `--max-num-seqs 1`.
- Licencia MIT permisiva para uso comercial, pero el modelo base y sus datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- Sin datos publicados sobre sesgos, contexto máximo ni composición completa del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exla-ai/offstage-macos-cua-v2-8b-mlx-8bit
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-8B-Instruct
- Modelo hermano flagship: https://huggingface.co/exla-ai/offstage-macos-agent-9b-mlx-8bit
- Blog técnico: https://offstage.cloud/blog/open-weight-macos-cua-2026
- Benchmarks: https://offstage.cloud/benchmarks#cua
- Documentación de computer use: https://offstage.cloud/docs/computer-use
- Inferencia: https://offstage.cloud/inference
- Plataforma: https://offstage.cloud
