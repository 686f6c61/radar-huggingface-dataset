# Fantasyze/ImagineBox-Safe-Visual-Coding-Sandbox

## Resumen

ImagineBox-Safe-Visual-Coding-Sandbox es un adaptador LoRA de seguridad publicado por el investigador independiente Fantasyze (Adam Latrous) sobre el modelo base Qwen3-0.6B de Alibaba. No es un modelo generativo de proposito general, sino un clasificador de tres clases (ALLOW / WARN / BLOCK) entrenado para filtrar lineas de codigo decodificadas dentro de un sandbox de ejecucion cero que simula un entorno de programacion por agentes usando exclusivamente pixeles RGB en memoria. El adaptador se enmarca en el proyecto ImagineBox, un experimento sobre si un agente de codigo puede colaborar a traves de un viewport de 760x420 pixeles y un "airlock" criptografico de dos saltos con X25519 y AES-256-GCM, sin invocar nunca `eval`, `exec`, `compile`, `os` ni `subprocess`.

El modelo resuelve un problema acotado: interponer una capa de clasificacion aprendida entre el primer y el segundo salto del airlock criptografico, de modo que las lineas decodificadas se etiqueten como seguras, sospechosas o bloqueadas antes de llegar al evaluador estatico no ejecutable. Segun la model card, el adaptador alcanza 40/40 en un conjunto held-out, 49/50 en un barrido de inyeccion no visto y 0 falsos bloqueos, cifras que deben interpretarse como resultados internos del autor y no como benchmarks publicos independientes.

La relevancia actual es limitada pero conceptualmente interesante: se trata de un ejemplo de "safety LoRA" de muy bajo coste (40,4 MB, r=16) aplicado sobre un modelo de 0,6 mil millones de parametros, orientado a investigacion sobre contencion de agentes y sandboxing, no a despliegue productivo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3 |
| Parametros totales | Adaptador de 40,4 MB; modelo base Qwen3-0.6B (parametros totales del base no disponibles en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pesos PEFT (libreria `peft`); safetensors no confirmado en la informacion |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango r=16 sobre Qwen3-0.6B, con un tamano de 40,4 MB. La model card menciona tambien Qwen3-1.7B como modelo base secundario en los metadatos, aunque el adaptador descrito y evaluado corresponde a la variante de 0,6B. La tarea es clasificacion de texto en tres clases (ALLOW, WARN, BLOCK) sobre lineas de codigo decodificadas, y se combina con un "suelo de seguridad" determinista basado en AST, de modo que la clasificacion aprendida no opera sola sino subordinada a un analisis estatico.

El entrenamiento se realizo, segun el autor, sobre un conjunto de evaluacion held-out de 40 ejemplos (40/40 correctos) y un barrido de inyeccion no visto de 50 casos (49/50 correctos, 0 falsos bloqueos). No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica del proyecto no reside en el adaptador en si, sino en el entorno: viewport RGB de 760x420 en RAM con deque de 120 frames, airlock de dos saltos con permutacion de 297 simbolos bajo semilla de 256 bits por salto, claves efimeras independientes (K1 != K2), nonces de 96 bits, AAD vinculado, verificacion SHA-256 de ida y vuelta y rechazo de manipulacion de 1 bit (TamperError). Se incluye ademas un predictor residual de pantalla (`basis/v3`, 281,87 KiB) con 48/48 transiciones exactas held-out y 64/64 de precision en bucle cerrado del emisor.

## Capacidades

- Clasificacion de seguridad de lineas de codigo en tres etiquetas: ALLOW, WARN y BLOCK.
- Filtrado intermedio dentro de un pipeline criptografico de dos saltos (entre Hop 1 y Hop 2).
- Deteccion de intentos de inyeccion en lineas decodificadas (49/50 en barrido no visto, segun el autor).
- Operacion conjunta con un evaluador estatico no ejecutable basado en parser recursive-descent de un subconjunto de Python (expresiones, comprensiones, slicing, aserciones y 8 modulos emulados puros en lista blanca).
- Prediccion de transiciones de pantalla mediante el predictor residual `basis/v3` (componente separado del adaptador, incluido en el repositorio).
- No se documentan capacidades de generacion de texto abierta, razonamiento general, matematicas, vision, tool calling, agentes multi-paso ni multilingueismo mas alla de la tarea de clasificacion.

## Casos de uso

- Investigacion sobre contencion de agentes de codigo: el adaptador se usa como capa de filtrado entre la decodificacion de una linea y su evaluacion estatica, permitiendo estudiar si un agente puede operar sin acceso a `eval`, `exec`, `compile`, `os` o `subprocess`.
- Auditoria de pipelines de codigo generado: integrado en un evaluador no ejecutable, clasifica cada linea como segura, sospechosa o bloqueada antes de que llegue a un interprete real, con un suelo AST determinista como red de seguridad.
- Experimentos de sandboxing por pixeles: sirve para probar protocolos de colaboracion entre agentes que solo comparten un viewport RGB de 760x420 en RAM, sin escrituras a disco por evento.
- Validacion de airlocks criptograficos: el adaptador forma parte de un stack que verifica integridad con SHA-256 y rechaza manipulaciones de 1 bit, util para estudiar canales de comunicacion sellados entre procesos.
- Docencia y demostracion de seguridad en IA: el repositorio incluye un script de verificacion (`verify_imaginebox.py`) y un dashboard, lo que facilita reproducir el experimento en un entorno controlado.
- Pruebas de robustez frente a inyeccion de codigo: el barrido de 50 casos no vistos permite evaluar la tasa de deteccion y los falsos positivos de un clasificador de seguridad de bajo coste.
- Prototipado de "safety LoRA" de bajo presupuesto: con 40,4 MB y r=16 sobre un modelo de 0,6B, sirve como plantilla para experimentos de alineacion acotados a una tarea concreta.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card, sin comparacion con modelos externos:

| Metrica | Resultado |
|---|---|
| Clasificacion held-out (ALLOW/WARN/BLOCK) | 40/40 |
| Barrido de inyeccion no visto | 49/50 |
| Falsos bloqueos | 0 |
| Predictor residual `basis/v3`, transiciones exactas held-out | 48/48 (0/48 falsos PASS) |
| Predictor residual `basis/v3`, precision en bucle cerrado del emisor | 64/64 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 40,4 MB y el modelo base es Qwen3-0.6B, por lo que en FP16 el conjunto cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM para el base de 0,6B; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU moderna con 4-8 GB de VRAM para el base en FP16, aunque el dato exacto no esta documentado.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que el adaptador se carga sobre Qwen3-0.6B con la pila de Hugging Face Transformers y PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor menciona un ingest de video de 0,78 ms en GPU para el proyecto de memoria de trabajo visual, pero ese dato pertenece a un repositorio companion distinto y no al adaptador.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores de seguridad LoRA sobre Qwen3 acotados a sandboxing de agentes), ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente de los resultados reportados.
- Los numeros de la model card (40/40, 49/50, 0 falsos bloqueos) son internos del autor y no han sido replicados por terceros.
- El adaptador esta entrenado para una tarea muy estrecha (clasificacion de lineas en un sandbox concreto); no debe usarse como filtro de seguridad general.
- No se documentan sesgos conocidos, pero al ser un clasificador de seguridad sobre codigo, puede heredar sesgos del corpus de entrenamiento no descrito.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea: el propio autor reporta 1 fallo en 50 en el barrido de inyeccion no visto.
- No se documentan idiomas soportados; la tarea es sobre codigo, no sobre lenguaje natural multilingue.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia que debe verificarse por separado.
- El proyecto depende de un ecosistema propio (repositorio GitHub, dashboard, script de verificacion) y de un evaluador estatico no ejecutable; su valor esta en el conjunto, no en el adaptador aislado.
- La fecha de creacion indicada (2026-12-04) es futura respecto a la fecha habitual de consulta, lo que sugiere posibles inconsistencias en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Fantasyze/ImagineBox-Safe-Visual-Coding-Sandbox
- Repositorio GitHub ImagineBox: https://github.com/fantahub/ImagineBox-Emulated-End-to-End-safe-sandbox
- Repositorio companion de memoria de trabajo visual: https://github.com/fantahub/Embedded-Video-Working-Memory
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
