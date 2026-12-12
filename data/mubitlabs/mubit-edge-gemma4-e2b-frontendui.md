# MubitLabs/Mubit-Edge-Gemma4-E2B-FrontendUI

## Resumen

Mubit-Edge-Gemma4-E2B-FrontendUI es un modelo multimodal de pesos abiertos especializado en ingeniería de frontend, desarrollado por MubitLabs mediante una técnica propietaria de programación en el espacio de pesos denominada Mubit. Se construye a partir de google/gemma-4-E2B-it, el modelo multimodal de Google DeepMind, y está orientado a la generación de HTML, CSS y JavaScript responsivo y accesible. El modelo reporta 5.104.297.539 parámetros totales con arquitectura de embeddings por capa (Per-Layer Embeddings, PLE) y un tamaño efectivo declarado de 2B.

La propuesta central es convertir un modelo generalista en un especialista de dominio sin reentrenamiento convencional: según la model card, las tasas de aprobación estricta en pruebas en vivo con Playwright y axe-core pasan de 0,0% en el modelo base a 100,0% en este checkpoint, con una puntuación compuesta del verificador que sube de 0,6686 a 0,9186. El modelo se distribuye como un checkpoint BF16 estándar sin hooks, con trust_remote_code=False, lo que simplifica su integración en pipelines existentes de transformers y vLLM.

Es relevante ahora porque aborda un problema concreto y medible: la generación de interfaces web que superen validaciones automáticas de accesibilidad WCAG y de maquetación responsiva. Además, incluye un mecanismo reversible de memoria dispersa sobre los embeddings por capa que permite inyectar y eliminar hechos de forma bit-exacta, una primitiva interesante para gobernanza de datos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Per-Layer Embeddings (PLE), derivada de Gemma 4 E2B |
| Parametros totales | 5.104.297.539 |
| Parametros activos | 2B efectivos (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; exportable a ONNX/WebGPU con cuantización (Q4 reportado con huella de ~1.750 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); exportable a ONNX para WebGPU |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E2B-it, un transformer multimodal de tipo image-text-to-text. La particularidad estructural es el uso de Per-Layer Embeddings (PLE): una tabla de embeddings adicional por capa que la model card cifra en 262.144 filas, lo que explica la diferencia entre los 2B efectivos y los 5,12B totales. Sobre esa base, MubitLabs aplica programación en el espacio de pesos, es decir, modificación directa de pesos para compilar políticas y habilidades de dominio en lugar de un ajuste fino supervisado convencional.

Los datos de entrenamiento declarados son exclusivamente de licencia permisiva: HuggingFaceM4/WebSight v0.2 (CC-BY-4.0) y especificaciones de UI responsivas y accesibles bajo Apache-2.0. No se detalla el número de tokens ni si hubo RLHF o DPO. La evaluación se realiza sobre tareas estrictamente reservadas: 10 capturas de SALT-NLP/Design2Code-hf y 10 especificaciones de UI no vistas, en Chromium headless a 1440×900 y 375×812 con axe-core 4.10.2. Como innovación destacable, el release incluye un delta disperso y reversible sobre la tabla PLE (ple_repofact_demo.safetensors) que inyecta 32 hechos sintéticos en 90 filas (0,0343% de la tabla) y cuya resta restaura los logits de forma bit-exacta.

## Capacidades

- Generación de HTML, CSS y JavaScript a partir de capturas de pantalla o especificaciones textuales de interfaz.
- Maquetación responsiva verificada en dos viewports (escritorio 1440×900 y móvil 375×812) sin desbordamiento horizontal.
- Cumplimiento de accesibilidad WCAG validado con axe-core 4.10.2 (cero incidencias críticas o graves en la evaluación reportada).
- Estructura DOM semántica válida.
- Capacidad multimodal image-text-to-text heredada del modelo base.
- Memoria dispersa reversible sobre PLE para inyectar y eliminar hechos de dominio con restauración bit-exacta.
- Exportación a ONNX/WebGPU para ejecución en navegador mediante Transformers.js.
- Servicio compatible con vLLM y transformers (>= 5.0) sin código remoto.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Generación de prototipos de interfaz desde mockups: dado un screenshot, el modelo produce HTML/CSS/JS responsivo que pasa validaciones automáticas de maquetación, adecuado por su especialización en Design2Code.
- Auditoría y corrección de accesibilidad en CI/CD: integrado en un pipeline que renderiza la página en Chromium headless y ejecuta axe-core, el modelo puede regenerar componentes que fallen criterios WCAG.
- Componentes de UI accesibles en producción: generación de formularios, tablas y navegación con estructura DOM semántica, reduciendo el trabajo manual de revisión.
- Conversión de diseños a código en equipos de frontend: el modelo traduce especificaciones textuales de diseño a implementaciones responsivas verificables en dos viewports.
- Ejecución en el navegador vía WebGPU: al exportarse a ONNX, permite asistentes de frontend que corren en cliente sin backend, útil para herramientas de edición web en vivo.
- Inyección controlada de conocimiento de dominio: mediante el delta PLE, un equipo puede añadir hechos internos (puertos, CLIs, convenciones) y retirarlos después con restauración bit-exacta, útil para entornos con requisitos de gobernanza de datos.
- Generación de tests de regresión visual: el modelo puede producir variantes de UI para comparar con SSIM y detección de bordes frente a referencias.

## Benchmarks y rendimiento

Evaluación sobre 20 tareas reservadas (10 de Design2Code-hf y 10 especificaciones no vistas), en Chromium headless con axe-core 4.10.2.

| Metrica | Base (gemma-4-E2B-it) | Mubit-Edge-Gemma4-E2B-FrontendUI | Delta |
|---|---|---|---|
| Aprobación estricta global (escritorio + móvil + axe-core + DOM) | 0,0% | 100,0% | +100,0 pp |
| Puntuación compuesta del verificador | 0,6686 | 0,9186 | +0,2500 |
| Estructura DOM semántica válida | 0,0% | 100,0% | +100,0 pp |
| Cero errores de consola o página | 100,0% | 100,0% | 0,0 pp |
| Cero desbordamiento horizontal (1440×900 + 375×812) | 100,0% | 100,0% | 0,0 pp |
| axe-core 4.10.2 WCAG (0 críticos/graves) | 100,0% | 100,0% | 0,0 pp |
| Similitud visual Design2Code-hf (SSIM + bordes, n=10) | 0,0990 | 0,3488 | +0,2498 |

Memoria PLE reversible (32 hechos sintéticos de repositorio/CLI/puerto):

| Metrica PLE | Baseline distribuido | Tras inyección PLE | Tras desaprendizaje exacto |
|---|---|---|---|
| Recall exacto de 3 campos | 0,0% | 100,0% | 0,0% |
| Recall de puerto | 0,0% | 100,0% | 0,0% |
| Deriva de anclaje general vs. baseline | 0,000000 | KL = 0,000000 | 0,000000 (bit-exact) |

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 10-11 GB solo para pesos (5,12B parámetros), más overhead de activaciones y contexto; se recomienda 16-24 GB para inferencia cómoda.
- Cuantización Q4: huella declarada de aproximadamente 1.750 MB, apta para GPU de consumo con 6-8 GB.
- GPU recomendadas: A100 o H100 para BF16 con concurrencia; RTX 4090 (24 GB) para BF16 en una sola tarjeta; RTX 3060/4060 Ti (8-16 GB) para cuantizado.
- Cabe en GPU de consumo: sí, en cuantizado Q4 en tarjetas de 8 GB o superiores; en BF16 requiere 16 GB o más.
- Despliegue: vLLM (`vllm serve ... --dtype bfloat16`), transformers >= 5.0 con `AutoModelForImageTextToText`, y exportación ONNX/WebGPU para Transformers.js en navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Edge-Gemma4-E2B-FrontendUI | 5,12B totales / 2B efectivos | no disponible | Frontend accesible y responsivo | Apache-2.0 | Hugging Face |
| google/gemma-4-E2B-it | 5,12B totales / 2B efectivos | no disponible | Multimodal generalista | Apache-2.0 | Hugging Face |
| Design2Code / WebSight (referencias de tarea) | no disponible | no disponible | Conversión diseño-código | varía | Hugging Face |

La comparación directa con alternativas especializadas en generación de frontend no está disponible en la información proporcionada; el único contraste cuantificado es contra el modelo base.

## Limitaciones y advertencias

- La evaluación se limita a 20 tareas reservadas; el 100% de aprobación estricta debe interpretarse con cautela por el tamaño reducido de la muestra.
- El modelo está especializado en frontend: puede degradar su rendimiento en tareas generales respecto al modelo base, aunque la model card declara cero deriva en anclajes generales.
- La similitud visual con Design2Code-hf sigue siendo moderada (0,3488), lo que indica margen de mejora en fidelidad visual frente a la referencia.
- No se especifican idiomas soportados ni longitud de contexto; ambos datos son relevantes para producción y no están disponibles.
- Riesgo de alucinación inherente a modelos generativos: las interfaces generadas deben validarse siempre con pruebas automáticas antes de desplegar.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Gemma 4 y de los datasets empleados (WebSight CC-BY-4.0, Design2Code ODC-By).
- La técnica de programación en el espacio de pesos es propietaria (Mubit); la reproducibilidad del proceso de compilación no está documentada.
- Requiere transformers >= 5.0 para soporte nativo; versiones anteriores no cargarán el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Edge-Gemma4-E2B-FrontendUI
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Plataforma Mubit (beta): https://beta.mubit.ai
- Transformers.js: https://github.com/huggingface/transformers.js
- Dataset WebSight: https://huggingface.co/datasets/HuggingFaceM4/WebSight
- Dataset Design2Code: https://huggingface.co/datasets/SALT-NLP/Design2Code-hf
- Artefactos del repo: benchmark_summary.json, onnx_webgpu_config.json, sha256_manifest.json, ple_repofact_demo.safetensors (en la raíz del repositorio del modelo)
