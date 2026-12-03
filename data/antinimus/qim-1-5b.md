# Antinimus/Qim-1.5B

## Resumen

Qim-1.5B es un modelo de generacion de codigo de 1.543.714.304 parametros (1,54B) desarrollado por Antinimus mediante un fine-tuning supervisado (SFT) del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Cloud. Su especialidad es la generacion de codigo C++20 y, en particular, la construccion de interfaces con la libreria Dear ImGui en versiones 1.92-1.93+. El modelo es bilingue (ingles y ruso) y esta pensado para ejecutarse en hardware de consumo, tanto en GPU como en CPU.

La propuesta de valor del modelo es muy concreta: evitar la fuga de codigo boilerplate (como llamadas a `glfwInit()` o funciones `main()`) cuando se solicita codigo modular de UI, y reducir el uso de APIs obsoletas de ImGui. Para ello, el autor filtro los datos de entrenamiento verificando que las muestras de ImGui y C++20 compilasen con `g++ -std=c++20 -DIMGUI_DISABLE_OBSOLETE_FUNCTIONS` contra Dear ImGui 1.93.1.

Es relevante para desarrolladores que trabajan en herramientas internas, editores o aplicaciones de escritorio con ImGui y necesitan asistencia de codigo local sin depender de APIs en la nube. El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0) listas para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning LoRA SFT fusionado |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16, GGUF Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se ajusta mediante LoRA SFT con rango 16, `lora_alpha=32`, `lora_dropout=0.05` aplicado a todas las proyecciones lineales, con posterior fusion en pesos bfloat16. El entrenamiento se ejecuto en una AMD Radeon RX 9060 XT de 16 GB con ROCm/HIP.

La mezcla de datos combina tres fuentes: muestras de Dear ImGui 1.93.1 y C++20 de GitHub verificadas con `g++` (dataset `imgui_v3_verified`, con peso doble), 3.000 instrucciones filtradas de C++ procedentes de CodeFeedback y Magicoder, y 1.500 muestras de chat bilingue EN/RU de `ultrachat_200k` y `GrandMaster-PRO-MAX`. La innovacion principal es la verificacion por compilador de los datos de ImGui, que busca reducir alucinaciones de APIs obsoletas y fuga de boilerplate. No se documenta el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de codigo C++20, con enfasis en componentes de UI con Dear ImGui 1.92-1.93+.
- Implementacion de funciones y componentes de UI modulares sin boilerplate no solicitado (sin `glfwInit()`, `int main()` ni APIs obsoletas).
- Generacion de codigo C++ general a partir de instrucciones filtradas de CodeFeedback y Magicoder.
- Conversacion multi-turno bilingue en ingles y ruso, con plantilla de chat compatible con transformers.
- Generacion de texto general y asistencia conversacional, heredada del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistencia de codigo en editores de herramientas internas: el modelo genera funciones de UI ImGui (ventanas de ajustes, sliders, checkboxes) sin arrastrar boilerplate de inicializacion, lo que encaja en codebases modulares donde el bucle principal ya existe.
- Migracion de APIs obsoletas de ImGui: al haberse entrenado con `IMGUI_DISABLE_OBSOLETE_FUNCTIONS`, puede proponer reescrituras de widgets que usan funciones retiradas en 1.93.
- Prototipado rapido de paneles de depuracion: util para generar paneles de debug y estadisticas en aplicaciones de escritorio o motores graficos con ventana de contexto suficiente para pegar fragmentos de codigo existentes.
- Generacion de codigo en local sin conexion: las cuantizaciones GGUF Q4_K_M (940 MB) y Q5_K_M (1,05 GB) permiten ejecutarlo en portatiles y CPUs, adecuado para entornos con restricciones de privacidad o sin acceso a APIs externas.
- Soporte bilingue para equipos hispanohablantes que trabajan con documentacion en ruso o ingles: el modelo entiende prompts en ambos idiomas y mantiene sintaxis C++20 limpia en la salida.
- Educacion y ejemplos de ImGui: puede producir ejemplos didacticos de widgets, layouts y tablas para tutoriales o documentacion interna, siempre con verificacion por compilador.
- Generacion de tests unitarios y casos de depuracion en C++: a partir de fragmentos de codigo, el modelo puede proponer escenarios de prueba, aunque con fiabilidad limitada por su tamano.

## Benchmarks y rendimiento

El autor publica resultados en el Europa ImPlus BenchMark (EIPB): 100 tareas de C++20 y Dear ImGui 1.93.1 en 8 categorias, compiladas con MinGW-W64 GCC 16.2.0 y `IMGUI_DISABLE_OBSOLETE_FUNCTIONS`, evaluadas el 2026-11-29. La puntuacion estricta pondera tareas resueltas por dificultad (1, 2 y 3 puntos; maximo 193).

| Modelo | Compilado | Resueltas (estricto) | EIPB Score | EIPB Partial |
|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (base) | 22/100 | 0/100 | 0,00% | 1,64% |
| Qim-1.5B | 25/100 | 1/100 | 0,52% | 1,99% |
| Claude Opus 5.5 (Web Chat, effort High) | 94/100 | 89/100 | 88,08% | 90,07% |

Desglose por categoria (EIPB Partial %):

| Categoria | Tareas | Pts max | Base (1.5B) | Qim-1.5B | Claude Opus 5.5 (High) |
|---|---|---|---|---|---|
| Core Widgets | 15 | 19 | 8,8% | 11,4% | 100,0% |
| Input & Popups | 15 | 31 | 0,0% | 2,2% | 100,0% |
| Layout & Tables | 15 | 30 | 0,0% | 1,7% | 100,0% |
| Custom Rendering | 15 | 30 | 0,0% | 0,0% | 100,0% |
| Fonts, Style & IO | 12 | 24 | 4,2% | 0,0% | 70,8% |
| Architecture C++ | 13 | 29 | 0,0% | 0,0% | 77,0% |
| Debugging | 10 | 16 | 3,1% | 3,1% | 65,6% |
| Projects | 5 | 14 | 0,0% | 0,0% | 100,0% |

Nota de reproducibilidad del autor: Claude Opus 5.5 se ejecuto via Web Chat con effort High el 2026-11-29; en su propia ejecucion con Linux GCC obtuvo 97/100 (97,41% estricto / 98,88% parcial), pero en el entorno local Windows MinGW GCC 16.2.0 fallaron 6 tareas de compilacion y 2 de fuentes. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3-4 GB para pesos mas overhead de activaciones y cache KV.
- VRAM estimada con GGUF: Q8_0 unos 1,53 GB, Q5_K_M unos 1,05 GB y Q4_K_M unos 940 MB, mas overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RX 7600, etc.); en GPU de datacenter como A100 o H100 funciona sin problema pero esta sobredimensionado.
- Cabe en GPU consumer y en CPU: las cuantizaciones Q4_K_M y Q5_K_M estan pensadas para inferencia en CPU y baja VRAM.
- Opciones de despliegue: transformers (con `device_map="auto"`), llama.cpp (binario `llama-cli` con GGUF), Text Generation Inference (tag `text-generation-inference`) y Ollama mediante importacion del GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qim-1.5B | 1,54B | no disponible | C++20 + Dear ImGui, EN/RU | Apache 2.0 | Hugging Face, GGUF |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | no disponible | Codigo general, multilingue | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B aprox. | no disponible | Codigo general, mayor capacidad | Apache 2.0 | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | Modelo propietario de proposito general | propietaria | API/Web Chat |

Frente a su modelo base, Qim-1.5B mejora ligeramente en EIPB (0,52% frente a 0,00% estricto; 1,99% frente a 1,64% parcial) y en tasa de compilacion (25/100 frente a 22/100), a costa de perder rendimiento en la categoria Fonts, Style & IO (0,0% frente a 4,2%). Frente a modelos mayores como Qwen2.5-Coder-7B o Claude Opus 5.5, la diferencia de capacidad es muy amplia, como refleja el benchmark del autor.

## Limitaciones y advertencias

- Modelo de 1,5B parametros: la fiabilidad del codigo generado es limitada; solo 1 de 100 tareas EIPB se resolvio por completo y 25 de 100 compilaron.
- Riesgo alto de alucinacion en APIs de ImGui y en logica C++ compleja; el autor recomienda verificar siempre el codigo con el compilador antes de usarlo en produccion.
- El benchmark EIPB es propio del autor y no ha sido validado de forma independiente; los resultados no son directamente comparables con benchmarks estandar.
- Cobertura limitada de categorias: 0,0% en Custom Rendering, Architecture C++ y Projects, y regresion en Fonts, Style & IO respecto al modelo base.
- Idiomas: solo ingles y ruso documentados; el rendimiento en castellano no esta evaluado.
- Longitud de contexto no documentada; conviene no asumir ventanas largas sin verificar la configuracion del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse en pipelines automatizados.
- El modelo incluye direcciones de donacion en su model card; no constituyen un aval tecnico ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antinimus/Qim-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/blob/main/LICENSE
- Cuantizaciones GGUF: https://huggingface.co/Antinimus/Qim-1.5B/tree/main/gguf
- Perfil del autor: https://huggingface.co/Antinimus
