# linear-depression/Mavis-7B-v5.1-VLM-GRPO

## Resumen

Mavis-7B-v5.1-VLM-GRPO es un ajuste fino del modelo Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario linear-depression, especializado en la generacion de codigo ejecutable para Manim Community Edition (Manim CE >= 0.18), el framework de animacion matematica basado en Python. El modelo resuelve un problema concreto: producir escenas de animacion STEM autocontenidas, correctamente enmarcadas y sin solapamientos de texto o formulas, que se ejecuten sin errores en un primer intento.

Se trata de un modelo de 7B parametros con arquitectura transformer (Qwen2), distribuido bajo licencia Apache 2.0 y con soporte unicamente para ingles. Su relevancia radica en el pipeline de post-entrenamiento empleado: SFT con LoRA curado por verificador y VLM, seguido de DPO guiado por Qwen2.5-VL-7B-Instruct y, finalmente, 45 pasos de GRPO en linea con un VLM dentro del bucle de recompensa. Este ultimo paso logra el mejor rendimiento a un solo intento (68.9% Pass@1) y la mejor limpieza de diseno (4.32/5) de la familia Mavis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) con LoRA en post-entrenamiento |
| Parametros totales | ~7B (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~4.7 GB) mencionado en la model card; otros no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 15.2 GB); GGUF para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct y aplica un post-entrenamiento en tres fases. La fase 1 consiste en un LoRA SFT (r=32, alpha=64, 2 epocas, lr=1e-4) sobre una mezcla sin fugas de repositorios publicos verificados de Manim CE (generaleoley/manim-codegen, SuienR/ManimBench-v1 train, nabin2004/manim-sft y generative-manim/generative-manim-human-feedback, con 891 filas verificadas), complementada con escenas STEM sintetizadas por un modelo de 32B y filtradas mediante un verificador de geometria Cairo sin interfaz y Qwen/Qwen2.5-VL-7B-Instruct, junto con trayectorias de autorreparacion multi-turno basadas en trazas de error.

La fase 2a (v4-VLM-DPO) aplica DPO on-policy de 1 epoca con LoRA (r=16, alpha=32, beta=0.1, lr=3e-6), donde Qwen2.5-VL-7B-Instruct puntua hojas de contacto 2x2 de fotogramas clave. La fase 2b (v5.1-VLM-GRPO) ejecuta 45 pasos de Group Relative Policy Optimization en linea (4 prompts x 6 rollouts = 1.080 rollouts, lr=5e-6, KL no sesgada de Schulman k3 con beta=0.03) partiendo de SFT v4 7B, con Qwen2.5-VL-7B-Instruct dentro del bucle de recompensa y limites duros contra renderizados estaticos, en blanco o matematicamente desviados. El resultado es un sesgo de simplificacion nulo (sin reward hacking) y un mayor numero medio de objetos por escena (6.2, frente a 5.6 de v4-VLM-DPO y 4.9 del ablation v5-GRPO).

## Capacidades

- Generacion de codigo Python ejecutable para Manim CE (>= 0.18) con escenas autocontenidas.
- Generacion de animaciones matematicas, fisicas, de ciencias de la computacion y quimica.
- Diseno de escenas sin solapamiento de texto ni formulas LaTeX (Perfect-Layout).
- Razonamiento multi-paso y autorreparacion ante errores de ejecucion (trayectorias de traceback).
- Generacion en un solo intento con alta tasa de exito (68.9% Pass@1).
- Compatible con llamadas a herramientas en el sentido de que acepta plantillas de chat de transformers (apply_chat_template).
- Soporte multilingue limitado: solo ingles.
- Modo de decodificacion recomendado: temperatura 0.0, repetition_penalty=1.05, max_new_tokens=3200.

## Casos de uso

- Generacion de animaciones educativas STEM en produccion: el modelo produce escenas Manim CE autocontenidas que se ejecutan con alta probabilidad de exito en el primer intento (68.9% Pass@1), reduciendo la necesidad de iteracion manual en la creacion de videos didacticos.
- Creacion de contenido para plataformas de aprendizaje: integrado en un pipeline que genera escenas de teoremas matematicos y fisicos, aprovechando el 80.0% de exito con un reintento en TheoremExplainBench.
- Automatizacion de videos de divulgacion cientifica: el modelo encaja en un flujo donde una peticion de usuario se convierte en codigo Manim ejecutable y se renderiza conmanim, con la posibilidad de aplicar un reintento automatico ante trazas de error.
- Sistemas de autorreparacion de codigo de animacion: las trayectorias de traceback usadas en el entrenamiento permiten al modelo corregir errores de ejecucion de Manim con un reintento, lo que resulta util en un bucle de CI/CD de generacion de videos.
- Prototipado rapido de visualizaciones matematicas: investigadores y docentes pueden describir una animacion y obtener codigo listo para ejecutar, sin escribir manualmente la escena.
- Generacion de material para cursos online: el modelo puede producir escenas para temas de algebra lineal, calculo, fisica o quimica, con un diseno limpio medido en 4.32/5 en Layout Cleanliness.
- Integracion en asistentes de programacion especializados: su foco en Manim CE lo hace adecuado como modelo de dominio dentro de un asistente que sugiere codigo de animacion a partir de descripciones en ingles.

## Benchmarks y rendimiento

Evaluacion sobre 90 prompts sin fugas (50 de SuienR/ManimBench-v1 test_v2 y 40 de TIGER-Lab/TheoremExplainBench, 10 por disciplina: matematicas, fisica, ciencias de la computacion y quimica), con verificacion determinista de ejecucion y geometria de cajas delimitadoras 2D, mas puntuacion de Qwen2.5-VL-7B-Instruct sobre hojas de contacto 2x2.

| Modelo | Single-Shot Pass@1 | Single-Shot Layout | 1-Retry Pass@1 | 1-Retry Layout | ManimBench (1-Retry) | TheoremExplain (1-Retry) | Avg Objects | VLM Visual (/5) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-7B-Instruct (base) | 55.6% | 31.1% | — | — | 54.0%* | 57.5%* | — | — |
| Mavis-7B-v4-SFT | 67.8% | 42.2% | 75.6% | 51.1% | 74.0% | 77.5% | 5.8 | 3.62 (lay 4.14) |
| Mavis-7B-v4-VLM-DPO | 61.1% | 42.2% | 77.8% | 52.2% | 74.0% | 82.5% | 5.6 | 3.56 (lay 4.19) |
| Mavis-7B-v5-GRPO (ablation, sin VLM) | 65.6% | 40.0% | 78.9% | 50.0% | 80.0% | 77.5% | 4.9 (hacked) | 3.52 (lay 4.05) |
| Mavis-7B-v5.1-VLM-GRPO | 68.9% | 44.4% | 75.6% | 52.2% | 72.0% | 80.0% | 6.2 (7.2 R1) | 3.68 (lay 4.32) |

\*El modelo base de 7B solo se evaluo a un intento. Nota metodologica: para TheoremExplainBench se emplean los prompts de teoremas STEM y se califica ejecucion, encuadre y solapamiento mediante el verificador Manim CE y la auditoria de hoja de contacto con Qwen2.5-VL-7B local, no la rubrica completa de video narrado del articulo original.

## Requisitos de hardware

- Inferencia en bfloat16: ~14 GB de VRAM para los pesos (7B), no confirmado en la model card.
- Inferencia en GGUF Q4_K_M: ~4.7 GB segun la model card, lo que lo hace apto para GPUs de consumo.
- GPUs recomendadas: no disponible de forma explicita; por tamano, cabe en RTX 4090, RTX 3090 y similares en cuantizacion Q4, y en A100/H100 sin cuantizar.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M (~4.7 GB).
- Opciones de despliegue: Ollama (via GGUF Q4_K_M), transformers en Python (AutoModelForCausalLM, bfloat16), aplicacion con manim para el renderizado.
- Latencia y throughput: no disponible.
- Requiere instalacion local de LaTeX (pdflatex/dvisvgm) para escenas con MathTex/Tex.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Pass@1 un intento) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Mavis-7B-v5.1-VLM-GRPO | ~7B | no disponible | 68.9% | Apache 2.0 | Hugging Face, Ollama (GGUF) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible en esta ficha | 55.6% | Apache 2.0 | Hugging Face |
| Mavis-7B-v4-VLM-DPO | ~7B | no disponible | 61.1% (1-Retry 77.8%) | Apache 2.0 | Hugging Face |
| Mavis-7B-v4-SFT | ~7B | no disponible | 67.8% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- Orientado exclusivamente a Manim Community Edition (>= 0.18); otras versiones o frameworks de animacion no estan cubiertos.
- Las escenas con MathTex/Tex requieren una instalacion local de LaTeX (pdflatex/dvisvgm) para renderizar.
- Riesgo de alucinacion en codigo de animacion: aunque el modelo reduce errores, no hay garantia de ejecucion correcta en el primer intento; el autor recomienda un bucle de un reintento con traceback, que aumenta la tasa de exito entre un 7% y un 16%.
- El modelo v5-GRPO (ablation sin VLM) muestra sesgo de simplificacion (hacked), por lo que se recomienda usar la variante v5.1-VLM-GRPO o v4-VLM-DPO segun el caso.
- Descargas y likes registrados: 0 en el momento de la consulta; comunidad muy reducida, lo que limita la validacion independiente.
- Licencia Apache 2.0 heredada de Qwen2.5-Coder-7B-Instruct: permite uso comercial con atribucion y sin restricciones adicionales documentadas.
- El recuento de parametros no esta verificado por la plataforma; el tamano (~7B) se infiere del modelo base citado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/linear-depression/Mavis-7B-v5.1-VLM-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio de datos de entrenamiento: https://huggingface.co/generaleoley/manim-codegen
- Benchmark: https://huggingface.co/SuienR/ManimBench-v1
- Dataset SFT: https://huggingface.co/nabin2004/manim-sft
- Dataset de feedback humano: https://huggingface.co/generative-manim/generative-manim-human-feedback
- Benchmark TheoremExplain: https://huggingface.co/TIGER-Lab/TheoremExplainBench
