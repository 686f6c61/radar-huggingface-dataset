# Axiom-Workspace/AxiomIA

## Resumen

AxiomIA es una familia de modelos de lenguaje multilingües con capacidad de razonamiento, desarrollada y mantenida por MrAxiom y alojada en infraestructura europea de GPU de OVHcloud. La familia se distribuye en tres variantes —AxiomIA-Flash, AxiomIA-Standard y AxiomIA-Super— orientadas respectivamente a latencia ultrabaja, uso general equilibrado y razonamiento profundo con ingeniería de software compleja. Los tres modelos comparten una ventana de contexto de 128K tokens y soporte multimodal de visión.

El modelo resuelve el problema de asistencia conversacional rápida combinada con generación de código de pila completa (HTML/CSS/JS, TypeScript, Python, Lua y SQL) y razonamiento estructurado, con especial énfasis en calidad de prosa en francés e inglés. Su relevancia actual radica en que ofrece acceso mediante una API compatible con OpenAI (`https://api.axiom-ia.com/v1`), con trazas de razonamiento opcionales, visión para análisis de documentos e imágenes, y anclaje web en la plataforma Axiom IA.

AxiomIA-Super, la variante tope de gama, declara resultados de 76,4 en MMLU-Pro, 84,2 en MATH-500, 89,6 en HumanEval y 58,1 en GPQA Diamond, además de 96,2 en GSM8K y 61,8 en LiveCodeBench v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (toda la familia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr, en, multilingual |
| Licencia | axiom-ia-license (licencia propia, `license: other`) |
| Formato de pesos | no disponible (acceso vía API OpenAI-compatible; el repositorio de Hugging Face ocupa 0.0 GB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna (transformer, MoE, híbrida u otra), ni el número de parámetros, ni la composición del dataset de entrenamiento. Tampoco se indica si hubo RLHF, DPO u otra técnica de alineación, ni el número de tokens consumidos durante el preentrenamiento.

Los únicos datos técnicos declarados por el autor son de comportamiento inferencial: exposición opcional de un flujo de razonamiento (`reasoning_content`) previo a la respuesta final en AxiomIA-Standard y AxiomIA-Super, con cadena de pensamiento completa en Super; tiempo hasta el primer token (TTFT) típico de ~0,4 s en Flash, ~0,8 s en Standard y ~1,4 s en Super; y un pipeline de recuperación web integrado en la plataforma Axiom IA para consultas factuales actualizadas.

## Capacidades

- Generación de texto conversacional multilingüe, con fluidez nativa en francés e inglés y optimización hacia prosa concisa y no robótica.
- Razonamiento estructurado con traza opcional (`reasoning_content`) en Standard y Super; cadena de pensamiento completa en Super.
- Generación de código de pila completa: HTML/CSS/JS, TypeScript, Python, Lua y SQL, con salidas autocontenidas.
- Matemáticas, desde aritmética escolar hasta competición (GSM8K y MATH-500) y razonamiento científico de nivel de posgrado (GPQA Diamond).
- Visión y análisis de documentos: inspección de interfaces, lectura de diagramas y depuración a partir de capturas de pantalla de código.
- Anclaje web en vivo mediante el pipeline de recuperación de la plataforma Axiom IA.
- Instrucciones y formato: IFEval estricto de 87,3 en Super.
- Soporte de tool calling, function calling y uso agéntico: no disponible (no se documenta en la información proporcionada).
- Capacidades de audio: no disponible (no se documentan).
- Modos de razonamiento con etiquetas think: no documentados en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: los tres modelos aceptan conversaciones multi-turno aprovechando la ventana de 128K tokens, y AxiomIA-Flash ofrece un TTFT de ~0,4 s para respuestas casi inmediatas en canales de chat en francés o inglés.
- Generación de código en producción: AxiomIA-Super (89,6 en HumanEval, 61,8 en LiveCodeBench v5) permite generar módulos de HTML/CSS/JS, TypeScript, Python o SQL autocontenidos e integrarlos en pipelines de revisión.
- Depuración por captura de pantalla: la capacidad de visión del modelo permite inspeccionar capturas de errores de interfaz o de consola y proponer correcciones concretas.
- Tutoría educativa y verificación matemática: el flujo de razonamiento de Standard y Super permite auditar el paso a paso de una solución a problemas de MATH-500 o GPQA antes de mostrarla al alumno.
- Redacción técnica y documentación multilingüe: la optimización específica en francés e inglés (89,4 en FrenchBench en Super) la hace adecuada para documentación de producto y writing técnico en ausencia de traducción intermedia.
- Análisis de documentos con visión: lectura de diagramas de arquitectura, tablas escaneadas y maquetas UI para generar descripciones estructuradas o especificaciones.
- Consultas factuales con datos frescos: el pipeline de recuperación web de la plataforma Axiom IA cubre preguntas que requieren información posterior al corte de entrenamiento.
- Asistencia de programación con latencia ultrabaja: AxiomIA-Flash, con 80,5 en HumanEval y ~0,4 s de TTFT, encaja en autocompletado y borradores rápidos dentro del editor.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados; entornos zero-shot/few-shot con temperatura 0,0 para benchmarks deterministas y 0,6 para pass@1; instantáneas servidas vía API en OVHcloud Europa, release 2026-12):

| Benchmark | Categoria | AxiomIA-Flash | AxiomIA-Standard | AxiomIA-Super |
|---|---|---|---|---|
| MMLU (5-shot) | Conocimiento general | 81,2 | 85,4 | 88,1 |
| MMLU-Pro (5-shot) | Multidominio dificil | 62,8 | 70,9 | 76,4 |
| FrenchBench | Frances | 83,5 | 87,2 | 89,4 |
| GSM8K (0-shot) | Matematicas escolares | 91,4 | 94,6 | 96,2 |
| MATH-500 (Pass@1) | Matematicas de competicion | 68,5 | 77,8 | 84,2 |
| GPQA Diamond | Ciencia de posgrado | 43,2 | 51,6 | 58,1 |
| HumanEval (Pass@1) | Codigo Python | 80,5 | 85,9 | 89,6 |
| LiveCodeBench (v5) | Codigo real | 44,1 | 53,7 | 61,8 |
| IFEval (Strict) | Seguimiento de instrucciones | 81,0 | 84,8 | 87,3 |

Todas las métricas figuran con `verified: false` en el model-index. Los resultados de MMLU-Pro, MATH-500, HumanEval y GPQA Diamond se presentan individualmente en el model-index solo para AxiomIA-Super.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no publica tamaños de parámetros ni pesos descargables.
- GPU recomendadas: no disponible; el acceso es vía API alojada en OVHcloud Europa, no se documenta despliegue propio.
- Compatibilidad con GPU de consumo: no disponible (no hay pesos publicados).
- Opciones de despliegue: API REST compatible con OpenAI (`https://api.axiom-ia.com/v1`) y aplicación web Axiom IA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFT típico declarado de ~0,4 s (Flash), ~0,8 s (Standard) y ~1,4 s (Super). Throughput (tokens/s): no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El tamaño de parámetros, la licencia de terceros y la disponibilidad en pesos abiertos no se documentan, por lo que una comparativa cuantitativa no es posible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AxiomIA-Flash | no disponible | 128K | axiom-ia-license | API OpenAI-compatible |
| AxiomIA-Standard | no disponible | 128K | axiom-ia-license | API OpenAI-compatible |
| AxiomIA-Super | no disponible | 128K | axiom-ia-license | API OpenAI-compatible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: el propio autor advierte de que, como todo modelo autorregresivo, AxiomIA puede producir ocasionalmente datos factuales inexactos o errores sutiles en código generado; recomienda revisar las salidas antes de desplegarlas en sistemas críticos.
- Limitaciones de contexto e idioma: la ventana es de 128K tokens; la optimización declarada cubre francés e inglés (más la etiqueta "multilingual" sin detalle de otros idiomas), y la calidad en otros idiomas no está cuantificada.
- Restricciones de licencia: la licencia es `axiom-ia-license` (etiqueta `license: other`); no se detallan términos de uso comercial, redistribución ni atribución, por lo que deben revisarse antes de cualquier uso en producción.
- Pesos no publicados: el repositorio de Hugging Face ocupa 0.0 GB y no se ofrecen formatos safetensors ni GGUF; el uso depende exclusivamente de la API, lo que impide despliegue on-premise, ajuste fino o cuantización propia.
- Benchmarks no verificados: sus resultados figuran con `verified: false` y son declarados por el autor, sin validación externa.
- Traza de razonamiento: solo está disponible en Standard y Super; Flash la expone como opcional. El formato de esas trazas no está especificado.
- Seguridad: el autor menciona controles automáticos antialuso y moderación en la plataforma, pero no detalla la política ni sus límites.
- Sin documentación arquitectónica ni de datos de entrenamiento consultable, no pueden auditarse la composición del dataset ni la posible contaminación de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/Axiom-Workspace/AxiomIA
- API compatible con OpenAI: https://api.axiom-ia.com/v1
- Aplicación web Axiom IA: no disponible
- Paper: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
