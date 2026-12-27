# Kawlyn/qwen2.5-coder-7b-instruct-q4_k_m-loom

## Resumen
Kawlyn/qwen2.5-coder-7b-instruct-q4_k_m-loom es un bundle cuantizado en formato Q4_K_M (4,68 GB) del modelo Qwen2.5-Coder-7B-Instruct de Qwen, empaquetado para el runtime HRX Loom v0.3.0 orientado a GPUs AMD de consumo de las arquitecturas RDNA4 y RDNA3. El modelo original es un transformer denso de 7.615.616.512 parametros entrenado especificamente para generacion y edicion de codigo, con soporte conversacional y uso en herramientas de desarrollo asistido.

El problema que aborda este bundle es el despliegue local de un modelo de codigo de 7,6B en GPUs de gama de consumo AMD: incluye configuraciones de compilacion especificas (presets `chat` de 16K de contexto con rows=4 y `chat-8gb` de 8K con rows=1) y la libreria `hrx-loom` para su servido mediante `loom-serve`. El autor lo ha verificado en una AMD Radeon RX 9060 XT de 8 GB (gfx1200), reportando 65,5 tok/s en generacion de codigo y 3.151 tok/s de prefill a 1K.

Es relevante porque amplia el ecosistema de inferencia local en hardware AMD con formatos GGUF compatibles con Lemonade (`lemonade pull`), y porque la ficha registra metricas de usabilidad concretas (10/18 en usabilidad general, 2/8 en JSON y tool calling, 3/3 en pruebas NIAH de 8K) que permiten evaluar el comportamiento real del modelo en tareas de agente y automatizacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16K (preset `chat`, rows=4) y 8K (preset `chat-8gb`, rows=1) |
| Tipos de cuantizacion | Q4_K_M (4,68 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (bundle HRX Loom v0.3.0) |

## Arquitectura y entrenamiento
El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer denso de 7,6B parametros especializado en codigo y con variante instructiva. No se dispone de datos detallados en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineamiento (RLHF, DPO u otras). El bundle distribuido por Kawlyn no modifica la arquitectura del modelo: aplica cuantizacion Q4_K_M de 4,68 GB y compilacion para el runtime HRX Loom v0.3.0, con dos presets que ajustan la ventana de contexto y el numero de filas de atencion (`rows`) para adaptarse a GPU de 8 GB.

Las innovaciones tecnicas del paquete se centran en el runtime y no en el modelo: soporte para RDNA4 y RDNA3, verificacion en gfx1200 (Radeon RX 9060 XT) y compatibilidad con el gestor Lemonade para descarga y despliegue. El modelo subyacente se clasifica como modelo de codigo conversacional, con pipeline no disponible en la metadata del Hub.

## Capacidades
- Generacion de codigo y asistencia de programacion (modelo especializado de codigo, Qwen2.5-Coder).
- Conversacion multi-turno mediante la variante Instruct, con etiquetas think recomendadas en el uso del modelo base.
- Uso en modo chat con 16K de contexto en el preset `chat` y 8K en el preset `chat-8gb`.
- Soporte de uso en herramientas tipo JSON y tool calling: el autor reporta una puntuacion de 2/8 en la categoria JSON/Tools, lo que indica uso viable pero limitado.
- Capacidad de agente y razonamiento de varios pasos: parcial, con puntuacion de usabilidad general de 10/18.
- Multilingue: no disponible en la metadata del Hub.
- Servido local remoto mediante `loom-serve` y formato GGUF compatible con Lemonade.

## Casos de uso
- Autocompletado y ayudantes de codigo en el IDE: el modelo puede servir completions sobre un contexto de hasta 16K tokens, adecuado para ficheros de codigo medianos y conversaciones de refactor, con la ventaja de ejecutarse en GPU AMD de consumo de 8 GB.
- Generacion de scripts y funciones en pipelines de desarrollo: el modelo es especializado en codigo y puede integrarse como endpoint local (`endpoints_compatible` en los tags) para tareas de generacion evaluadas en local y sin envio de codigo a la nube.
- Automatizacion de respuestas JSON estructuradas: con 2/8 de usabilidad en JSON/Tools, es adecuado para herramientas simples y debe validarse en produccion antes de depender de el en integraciones de function calling.
- Analisis de repositorios de tamano medio: el preset `chat` con 16K de contexto permite cargar varios ficheros y mantener conversaciones de revision de codigo.
- Asistente de educacion en programacion y nosotros-preguntas de code review: el modelo base Instruct admite conversacion multi-turno, y el bundle reduce el coste de infraestructura a una GPU de consumo.
- Prototipado y evaluación comparativa de runtime en RDNA4/RDNA3: el bundle incluye metricas de prefill (3.151 tok/s a 1K) y throughput (65,5 tok/s), lo que lo convierte en una referencia practica para medir el rendimiento de HRX Loom frente a otros backends.

## Benchmarks y rendimiento
El autor publica en la model card las siguientes metricas de ejecucion verificadas en una AMD Radeon RX 9060 XT (8 GB, gfx1200, RDNA4) con HRX Loom `@rdna4`:

| Metrica | Valor |
|---|---|
| Throughput en generacion de codigo | 65,5 tok/s |
| Eficiencia | 0,47 tok/s/W |
| Prefill a 1K | 3.151 tok/s |
| Usabilidad general | 10/18 |
| Usabilidad JSON/Tools | 2/8 |
| NIAH a 8K | 3/3 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros) para este bundle.

## Requisitos de hardware
- VRAM estimada para inferencia: el bundle ocupa 4,68 GB en Q4_K_M; con overhead de KV cache y activaciones, los presets oficiales apuntan a 8 GB de VRAM (preset `chat-8gb`, rows=1) y a un uso superior para el preset `chat` de 16K con rows=4.
- GPU verificada: AMD Radeon RX 9060 XT (8 GB, gfx1200, RDNA4).
- GPU recomendadas por familia: se soportan las arquitecturas RDNA4 y RDNA3 segun los tags; no se listan modelos concretos adicionales en la informacion proporcionada.
- Cabe en GPU de consumo: si, en la RX 9060 XT de 8 GB ya verificada; para otras tarjetas de 8 GB o mas con RDNA3/RDNA4 la disponibilidad es plausible pero no verificada en los datos.
- Opciones de despliegue: HRX Loom v0.3.0 (`loom-serve`) y Lemonade (`lemonade pull Kawlyn/qwen2.5-coder-7b-instruct-q4_k_m-loom`). No se mencionan vLLM, llama.cpp ni TGI en la informacion disponible.
- Latencia y throughput: 65,5 tok/s de generacion de codigo y 3.151 tok/s de prefill a 1K en RX 9060 XT (ver seccion de benchmarks).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Rendimiento en este hardware |
|---|---|---|---|---|---|
| Kawlyn/qwen2.5-coder-7b-instruct-q4_k_m-loom | 7,6B densos | 16K / 8K segun preset | Q4_K_M GGUF, HRX Loom v0.3.0 | Apache 2.0 | 65,5 tok/s; 3.151 tok/s prefill 1K en RX 9060 XT |
| Qwen/Qwen2.5-Coder-7B-Instruct (modelo base) | 7,6B densos | no disponible en esta ficha | safetensors, GGUF (no especificado aqui) | Apache 2.0 | no disponible |
| alternativas de 7B de codigo (CodeLlama 7B, DeepSeek-Coder 6,7B) | aproximadamente 6,7B-7B | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos de benchmarks ni de mediciones en esta misma GPU para los modelos alternativos en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias
- Usabilidad JSON/Tools limitada: 2/8 segun el autor, por lo que no se recomienda confiar en tool calling en produccion sin validacion previa.
- Usabilidad general moderada: 10/18, lo que sugiere que algunas tareas de agente o razonamiento multi-paso pueden fallar.
- Contexto limitado segun preset: 16K en `chat` y 8K en `chat-8gb`; documentos o repositorios mayores requieren troceado.
- Riesgo de alucinacion: inherente a modelos de 7,6B cuantizados a Q4_K_M; la cuantizacion puede degradar la precision en codigo y razonamiento respecto al modelo en bf16/fp16.
- Idiomas no disponibles: la model card no declara cobertura de idiomas; no asumir soporte multilingue homogeneo.
- Licencia Apache 2.0 con atribucion; no se mencionan restricciones adicionales para uso comercial en el bundle.
- Dependencia del runtime HRX Loom v0.3.0 y de Lemonade para el despliegue; no se documenta compatibilidad con backends generales (vLLM, llama.cpp, TGI).
- Creado y actualizado el 2026-12-27; 0 descargas y 0 likes en el Hub, por lo que no existe evidencia comunitaria de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Kawlyn/qwen2.5-coder-7b-instruct-q4_k_m-loom
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Benchmarks y dashboard del autor: https://kawlyn.github.io/rx9070xt-loom-models/
