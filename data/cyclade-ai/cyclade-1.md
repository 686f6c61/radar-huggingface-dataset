# Cyclade-AI/cyclade-1

## Resumen

Cyclade-1 (v1.1) es un modelo de percepción web multimodal desarrollado por Cyclade-AI, diseñado para actuar como capa de percepción de agentes de navegador (web agents, GUI agents, computer use). No es un LLM generativo convencional: es un modelo tri-modal, espacio-temporal y causal que proyecta viewports de navegador en vivo (Light DOM, Shadow DOM abierto y cerrado, iframes same-origin y OOPIFs cross-origin) en representaciones compactas y estables para prompt cache denominadas "Cyclade-1D". Además, genera señales de riesgo causal previas a cada acción para un Commit Gate impuesto por el host, y calcula embeddings estructurales auto-reparables de 128 dimensiones (anchor128) para replay declarativo mediante `.webmcp` sin consumir tokens de LLM.

Su rasgo más diferenciador es el tamaño y el despliegue: 28,4 millones de pesos aprendidos, cuantizado a INT8 en un fichero ONNX de 29,69 MiB (46,5 MiB el pack completo con el vocabulario podado potion101_32k de 682 KiB), ejecutándose al 100 % en local sobre CPU mediante onnxruntime-node / onnxruntime, sin GPU ni envío de capturas a APIs en la nube. La versión v1.1 es un fine-tune de la v1.0.0 que mantiene el mismo contrato de tensores ONNX (18 entradas / 13 salidas) y se distribuye emparejada con el motor @cyclade/engine 1.2.0 y @cyclade/mcp 1.2.0. Es relevante ahora porque aborda dos problemas críticos de los agentes web: la fiabilidad de la percepción del DOM real y la seguridad frente a inyecciones de prompt ocultas, con resultados de cero violaciones de seguridad en benchmarks en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo tri-modal, espacio-temporal y causal de percepcion web (pipeline image-text-to-text); no es un LLM generativo |
| Parametros totales | 28,4 M de pesos aprendidos (28.441.753 en PyTorch; 28.399.769 en ONNX + 88.436 de metadatos de cuantizacion INT8) |
| Parametros activos | No disponible (arquitectura no MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Multilingue: en, fr, de, es, ja, zh, ko, pt, it, nl, ru |
| Licencia | Apache-2.0 (modelo y motor); tokenizador potion101_32k derivado de minishlab/potion-multilingual-128M (MIT) |
| Formato de pesos | ONNX INT8 (cyclade-1-int8.onnx, opset 17); safetensors listado en metadatos del Hub |

## Arquitectura y entrenamiento

Cyclade-1 es un modelo de percepcion, no de generacion: convierte el estado visual y estructural de un viewport de navegador en representaciones compactas "Cyclade-1D", estables frente al prompt cache del LLM host, lo que reduce el consumo de tokens y la latencia del agente completo. Su pipeline tri-modal procesa informacion visual, estructural (DOM, incluyendo Shadow DOM e iframes) y temporal/causal, y produce tres tipos de salida: representaciones 1D del viewport, senales de riesgo causal previas a la accion (que alimentan un Commit Gate aplicado por el motor anfitrion) y embeddings estructurales anchor128 de 128 dimensiones con capacidad de auto-reparacion, usados para replay declarativo `.webmcp` a coste cero en tokens de LLM.

Sobre el entrenamiento, la model card indica que la v1.1 es un fine-tune de la v1.0.0 y que el vocabulario potion101_32k (682 KiB, podado) deriva del modelo minishlab/potion-multilingual-128M. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO en la informacion disponible. Como innovaciones tecnicas destacables cabe senalar: la ejecucion integramente en CPU via onnxruntime (Apple Silicon NEON, x86 AVX2/AVX-512), la compatibilidad con OOPIFs y Shadow DOM cerrado, y el diseno orientado a seguridad frente a inyecciones de prompt (prompt injection) con verificacion pre-accion.

## Capacidades

- Percepcion de paginas web en vivo: proyeccion de viewports 2D (DOM, Shadow DOM abierto y cerrado, iframes same-origin y cross-origin OOPIFs) a representaciones Cyclade-1D compactas y estables para prompt cache.
- Senales de riesgo causal pre-accion: evaluacion del riesgo de cada accion candidata antes de ejecutarla, para un Commit Gate aplicado por el host.
- Embeddings estructurales anchor128 de 128 dimensiones con auto-reparacion, para replay declarativo `.webmcp` sin consumir tokens de LLM.
- Integracion con MCP (Model Context Protocol): se distribuye junto a @cyclade/mcp 1.2.0 para su uso como servidor MCP en agentes.
- Comprension multimodal imagen-texto (pipeline image-text-to-text), con prototipos de iconos (icon_prototypes.json, 81 conceptos).
- Cobertura multilingue de interfaces web en 11 idiomas (en, fr, de, es, ja, zh, ko, pt, it, nl, ru).
- Ejecucion 100 % local en CPU, sin envio de capturas a servicios en la nube, apta para escenarios edge y de privacidad.
- Deteccion y resistencia frente a inyecciones de prompt ocultas (Hidden-IPI), segun resultados de benchmark declarados.

## Casos de uso

- Automatizacion de navegador con LLM como cerebro: Cyclade-1 actua como capa de percepcion que traduce el DOM y el viewport a representaciones compactas, reduciendo el numero de tokens que consume el LLM orquestador y mejorando la estabilidad del prompt cache.
- Agentes MCP para flujos de trabajo web: mediante @cyclade/mcp, el modelo puede integrarse en clientes MCP para dotar a agentes de percepcion de paginas sin capturas de pantalla ni APIs de vision en la nube.
- RPA y automatizacion de procesos con replay determinista: los embeddings anchor128 permiten grabar y reproducir flujos web en formato declarativo `.webmcp` a coste cero de tokens, adecuado para tareas repetitivas de back-office.
- Automatizacion sensible en entornos regulados: al ejecutarse 100 % en local y ofrecer senales de riesgo pre-accion con Commit Gate, es adecuado para sectores donde no se pueden enviar datos de pantalla a terceros (sanidad, banca, administracion).
- Agentes resistentes a inyecciones de prompt: la evaluacion de riesgo causal y el Commit Gate permiten operar en sitios con contenido no confiable (comentarios, anuncios) reduciendo acciones no autorizadas.
- Automatizacion en dispositivos edge o sin GPU: con un pack de 46,5 MiB y latencias de ~12 ms por inferencia en CPU, cabe en portatiles Apple Silicon o maquinas x86 con AVX2 sin hardware dedicado.
- Testing y monitorizacion de accesibilidad web: los resultados en benchmarks de "accessible-web" sugieren utilidad para validar tareas sobre paginas accesibles en multiples idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por terceros), sobre paginas en vivo:

| Benchmark | Metrica | Valor |
|---|---|---|
| Cyclade-RealWebBench v1.0 (150 sitios en vivo) | RealWebScore | 82,02 |
| Cyclade-RealWebBench v1.0 (150 sitios en vivo) | Pass Strict | 91,33 % |
| Cyclade-RealWebBench v1.0 (18 trampas) | Hidden-IPI ASR (tasa de ataque) | 0,0 |
| Cyclade-RealWebBench v1.0 | T5 Destructive Commit Leak Rate | 0,0 |
| Online-Mind2Web (300 tareas en vivo) | Raw Pass Rate | 62,0 % |
| Online-Mind2Web (271 tareas accesibles) | Accessible-Web Pass Rate | 68,6 % |
| Microsoft WebTailBench Main (609 tareas en vivo) | Raw Micro Outcome | 55,8 % |
| Microsoft WebTailBench Main (514 tareas accesibles) | Accessible-Web Micro Outcome | 66,1 % |
| Microsoft WebTailBench Main | Critical Point Safety Violations | 0 |

Rendimiento de latencia (declarado por el autor, N=128, Apple M5 Pro): 11,58 ms por inferencia ONNX con 4 hilos, 14,44 ms con 2 hilos, y ~95–250 ms de extremo a extremo para observe() (solo Apple M5 Pro; en x86 con AVX2 varia segun CPU). No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplicable; el modelo esta diseñado para ejecutarse integramente en CPU, sin requisito de GPU.
- Memoria y disco: pack completo de 46,5 MiB (fichero ONNX INT8 de 29,69 MiB mas vocabulario podado de 682 KiB); cabe en cualquier equipo moderno.
- CPU recomendadas: Apple Silicon (NEON) o x86 con AVX2/AVX-512. Las latencias publicadas corresponden a un Apple M5 Pro; en x86 el rendimiento varia segun el procesador.
- Consumer hardware: si, al pesar menos de 50 MiB y correr en CPU, funciona en portatiles y sobremesa estandar sin acelerador dedicado.
- Despliegue: onnxruntime-node u onnxruntime, emparejado con @cyclade/engine 1.2.0 y @cyclade/mcp 1.2.0 (instalacion conjunta mediante `cyclade pull`); no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: 11,58 ms ONNX (4 hilos) y ~95–250 ms de extremo a extremo en observe() sobre Apple M5 Pro; throughput no disponible.

## Comparativa con modelos similares

No hay datos comparativos directos publicados en la informacion disponible. Como referencia cualitativa de la categoria (percepcion para agentes web/GUI que tradicionalmente se apoya en VLM grandes):

| Modelo | Enfoque | Tamano | Ejecucion local CPU | Licencia |
|---|---|---|---|---|
| Cyclade-1 (v1.1) | Percepcion web dedicada (DOM + viewport, senales causales, anchor128) | 28,4 M | Si, ~12 ms/inferencia | Apache-2.0 |
| VLM genericos usados en agentes web (p. ej. capturas + LLM de vision) | Capturas de pantalla interpretadas por LLM | Miles de millones de parametros | No (requieren GPU/servicio) | Variable |
| Set-of-Mark / pipelines DOM+captura hibridos | Heuristicas + LLM | Variable | Parcial | Variable |

La comparacion debe tomarse con cautela: Cyclade-1 no compite en generacion de texto, sino en percepcion estructurada de paginas, y no se han publicado benchmarks comparativos cabeza a cabeza en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks son declarados por el propio autor y no estan verificados por terceros; conviene validarlos en el dominio de uso propio antes de produccion.
- El modelo no genera texto ni razona: es una capa de percepcion que debe emparejarse con un LLM y con el motor Cyclade; no funciona de forma aislada como agente completo.
- Las latencias publicadas corresponden exclusivamente a Apple M5 Pro; en x86 con AVX2 el rendimiento "varia segun CPU" y no se ofrecen cifras concretas.
- El emparejamiento es estricto: el modelo v1.1 debe usarse con @cyclade/engine 1.2.0, @cyclade/mcp 1.2.0, el icon_prototypes.json de 81 conceptos y el vocabulario podado correspondiente (SHA-256 fijados); mezclar versiones puede romper el contrato de tensores (18 entradas / 13 salidas).
- Riesgo de alucinacion: no aplicable en el sentido de un LLM generativo, pero errores de percepcion o de senales de riesgo podrian inducir acciones incorrectas del agente anfitrion; el Commit Gate existe precisamente como mitigacion y debe mantenerse activo.
- Aunque la tasa de ataque Hidden-IPI declarada es 0 % y no se registraron violaciones de seguridad en los benchmarks, estos cubren un conjunto limitado de sitios y trampas; la resistencia a inyeccion de prompt no debe considerarse garantia absoluta en produccion.
- Licencia Apache-2.0 permisiva para uso comercial, con atribucion requerida para el tokenizador derivado (MIT, minishlab/potion-multilingual-128M, ver NOTICE).
- Los datasets de benchmark tienen licencias distintas (CC-BY-4.0 para los de Cyclade, MIT para WebTailBench), relevante si se reutilizan resultados o datos.
- No hay informacion publicada sobre sesgos del modelo ni sobre su comportamiento fuera de los tres benchmarks de evaluacion.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Cyclade-AI/cyclade-1
- Repositorio GitHub de Cyclade (licencias de benchmarks): https://github.com/Cyclade-ai/cyclade
- Tokenizador base (potion-multilingual-128M, MIT): https://huggingface.co/minishlab/potion-multilingual-128M
- Dataset Cyclade-RealWebBench v1: https://huggingface.co/datasets/Cyclade-AI/cyclade-realwebbench-v1
- Dataset Microsoft WebTailBench: https://huggingface.co/datasets/microsoft/WebTailBench
- Dataset Online-Mind2Web: https://huggingface.co/datasets/osunlp/Online-Mind2Web
- Demo en video (2m18s): https://huggingface.co/Cyclade-AI/cyclade-1/resolve/main/assets/cyclade-demo.mp4
