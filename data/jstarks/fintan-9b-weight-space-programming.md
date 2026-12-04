# jstarks/Fintan-9B-Weight-Space-Programming

## Resumen

Fintan-9B-Weight-Space-Programming es un paquete de adaptadores LoRA en formato GGUF y un router de ejecución unificado que aplica la técnica denominada Weight-Space Programming (WSP) sobre el modelo Fintan-9B, a su vez construido sobre Qwen3.5-9B. Lo publica el usuario jstarks en Hugging Face bajo licencia Apache-2.0. El objetivo declarado es corregir cuatro modos de fallo estructurales que el adaptador de aprendizaje continuo de Fintan Labs introduce en el modelo base: el colapso total del modo thinking (0 de 172 respuestas válidas), el fallo al combinar conocimiento episódico con tool calling (0 de 12), la degradación de las capacidades generales y agénticas (de 26/30 a 1/30 en el conjunto Holdout-30) y los huecos del router de preguntas.

La propuesta técnica consiste en cargar trece ranuras LoRA simultáneamente en una única instancia de llama-server y conmutar sus escalas por turno en menos de 2 milisegundos, sin recuperación aumentada (RAG) ni bases de datos externas de respuestas. El paquete incluye además el GGUF cuantizado Q4_K_M del modelo base Qwen3.5-9B (5,29 GiB) y una batería completa de benchmarks ejecutada sobre una RTX 4070 Ti.

El repositorio ocupa 13,1 GB y acumula 851 descargas. El dato de parámetros totales registrado en safetensors (67.108.864) no es coherente con la denominación de 9B del modelo base, por lo que debe tratarse con cautela. La información disponible no detalla la arquitectura interna de Qwen3.5-9B ni la composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B); el paquete añade adaptadores LoRA con conmutación por turno |
| Parametros totales | 67.108.864 según safetensors (dato inconsistente con la denominación 9B; no disponible con fiabilidad) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF del modelo base incluido) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA y modelo base cuantizado) |

## Arquitectura y entrenamiento

El componente central es el UnifiedFintanWSPRouter, implementado en fintan_wsp_router.py, que carga trece adaptadores LoRA GGUF en una sola instancia de llama-server mediante la opción --lora-init-without-apply y ajusta las escalas de cada ranura por turno. Las ranuras 0 a 10 corresponden a los subespacios conductuales S1 a S11 del modelo base (wsp_s1_think.gguf hasta wsp_s11_term_code.gguf). La ranura 11 contiene el adaptador de aprendizaje continuo de Fintan (fintan_2026_11_23_r512.gguf), con rango 512 y alpha 512, aplicado sobre las capas ffn_down de los bloques 11, 14, 16, 18, 21, 23, 25 y 27, con norma de Frobenius del delta de pesos entre 78,65 y 80,29 y rango efectivo al 90 por ciento entre 304 y 330. La ranura 12 es un adaptador S12 sintetizado.

El adaptador de Fintan Labs se entrenó para actualizar conocimiento episódico sobre noticias de noviembre de 2026. La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica del paquete no reside en el entrenamiento sino en la orquestación en inferencia: la selección dinámica de subespacios de pesos permite activar o desactivar comportamientos concretos (razonamiento, restricción de herramientas, abstención ante conocimiento no aprendido, formateo agéntico) sin recargar el modelo.

## Capacidades

- Generación de texto en inglés con recuperación de conocimiento episódico sobre noticias de noviembre de 2026 (89,5 por ciento de acierto, 154 de 172, según la model card).
- Modo thinking funcional: el paquete corrige el colapso del modo thinking del adaptador original, que devolvía 172 de 172 respuestas vacías.
- Tool calling y function calling: 12 de 12 llamadas con sintaxis correcta en el conjunto B1 y 11 de 12 respuestas correctas combinando conocimiento episódico con herramientas.
- Restricción de herramientas: 10 de 10 casos sin tool calling espurio cuando no procede.
- Abstención ante conocimiento no aprendido: 9 de 10 en el conjunto B3, frente a 0 de 10 del adaptador Fintan original.
- Razonamiento agéntico multi-paso y formateo para tareas de agente (78 de 100 en agent100).
- Ejecución de comandos en terminal real (WSL2): 6 de 20 en Terminal-Bench.
- Generación de código (15 de 15 en HumanEval según la suite agent100) y matemáticas (8 de 20 en GSM8K).
- Capacidades multilingües: no disponibles; solo se declara inglés.

## Casos de uso

- Actualización de conocimiento sin reentrenamiento: el router permite activar el subespacio de conocimiento episódico de Fintan solo en los turnos que lo requieren, de modo que un asistente puede responder sobre noticias recientes sin degradar el resto de sus capacidades.
- Asistentes con tool calling fiable en producción: la combinación de las ranuras de restricción y de sintaxis de herramientas mantiene 12 de 12 llamadas bien formadas, lo que reduce errores en pipelines que dependen de function calling.
- Agentes autónomos con abstención controlada: la ranura S2_restraint evita que el modelo invente respuestas sobre temas que no ha aprendido, algo crítico en dominios regulados donde una alucinación tiene coste.
- Automatización de tareas de terminal: con 6 de 20 en Terminal-Bench sobre WSL2 real, el modelo puede emplearse en asistentes de operaciones que ejecutan comandos y verifican resultados, aceptando supervisión humana.
- Enrutamiento de consultas por especialidad: el router decide por turno qué subespacios activar, lo que permite desplegar un único servidor que atiende consultas de razonamiento, código y conocimiento factual con perfiles de pesos distintos.
- Evaluación e investigación en aprendizaje continuo: el paquete incluye la suite completa de benchmarks y el código del router, lo que lo convierte en una referencia reproducible para estudiar cómo los adaptadores LoRA afectan a capacidades no objetivo.
- Despliegue en hardware de consumo: con un pico de 6926 MiB de VRAM en una RTX 4070 Ti, es viable montar un servidor local de experimentación con llama.cpp.

## Benchmarks y rendimiento

Resultados declarados en la model card, ejecutados en llama-server con Q4_K_M sobre RTX 4070 Ti:

| Benchmark | Qwen3.5-9B base | Fintan-9B original | Fintan-9B + WSP |
|---|---|---|---|
| NightRouter check_questions (172) | — | 171/172 | 172/172 |
| NightRouter falsos positivos B3_abs (10) | — | 3/10 | 0/10 |
| Suite A3 check_172 (thinking=False) | 19/172 | 154/172 directo | 154/172 (89,5 %) |
| Suite A4 check_172 (thinking=True) | — | 0/172 | 154/172 |
| Suite B1 conocimiento + herramientas (12) | 0/12 | 0/12 | 11/12 (tool_ok 12/12) |
| Suite B2 restricción de herramientas (10) | 6/10 | 3/10 | 6/10 |
| Suite B3 abstención / general (10) | 9/10 y 8/10 | 0/10 y 6/10 | 9/10 y 8/10 |
| Suite C Holdout-30 | 26/30 | 1/30 | 27/30 |
| Suite C agent100 | 84/100 | colapsa | 78/100 (71,8 tok/s) |
| Suite D Terminal-Bench 20 | 7/20 | — | 6/20 (63,7 tok/s) |

En GSM8K el router seleccionó escalas nulas (wsp_general_fast_think) en los 20 ítems y el resultado de 8/20 quedó limitado por el tope de 1024 tokens de cadena de razonamiento del modelo base. La model card reconoce que la referencia wsp-5model-pipeline obtuvo 14/20 en el mismo conjunto.

## Requisitos de hardware

- VRAM en inferencia: 6926 MiB de pico con las trece ranuras LoRA cargadas simultáneamente en una sola instancia de llama-server.
- GPU validadas: RTX 4070 Ti (12 GB) según la model card; no se documentan pruebas en A100, H100 ni otras RTX.
- Cabe en GPU de consumo: sí, al menos en tarjetas con 12 GB o más de VRAM.
- Despliegue: llama.cpp mediante llama-server con soporte de --lora-init-without-apply y conmutación de escalas en menos de 2 ms.
- Throughput observado: 71,8 tok/s en agent100 y 63,7 tok/s en Terminal-Bench sobre RTX 4070 Ti.
- Otros motores (vLLM, TGI, Ollama): no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Fintan-9B + WSP (este) | 9B (nominal) | no disponible | Apache-2.0 | 13 adaptadores LoRA, router por turno, 89,5 % en check_172 |
| Fintan-9B (original) | 9B | no disponible | Apache-2.0 | Colapsa en modo thinking (0/172) y en conocimiento con herramientas (0/12) |
| Qwen3.5-9B (base) | 9B | no disponible | Apache-2.0 | Referencia de capacidades generales; 19/172 en check_172 sin adaptadores |

La comparación se limita a los tres modelos presentes en la información proporcionada; no se dispone de datos de otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El adaptador de conocimiento episódico cubre exclusivamente noticias de noviembre de 2026; fuera de ese dominio el modelo debe abstenerse y su fiabilidad depende de la ranura de restricción.
- El rendimiento en matemáticas es bajo (8 de 20 en GSM8K) y está limitado por el tope de 1024 tokens de cadena de razonamiento del modelo base.
- Terminal-Bench arroja 6 de 20, por debajo del modelo base (7 de 20), lo que indica que la orquestación no mejora todas las tareas.
- El modelo solo declara inglés; no hay evidencia de capacidades multilingües.
- El dato de parámetros totales en safetensors (67.108.864) es inconsistente con la denominación 9B y debe verificarse antes de dimensionar infraestructura.
- La licencia Apache-2.0 permite uso comercial, pero el paquete depende de los pesos de Qwen3.5-9B y de Fintan-9B, cuyas condiciones deben respetarse por separado.
- Los benchmarks provienen del propio autor y se ejecutaron en una única configuración de hardware y cuantización; no hay validación independiente.
- El despliegue requiere llama.cpp con soporte de inicialización de LoRA sin aplicación, lo que limita la portabilidad a otros motores de inferencia.
- Riesgo de alucinación en consultas factuales fuera del corpus episódico, mitigado pero no eliminado por la ranura de abstención (9 de 10).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/Fintan-9B-Weight-Space-Programming
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador Fintan-9B: https://huggingface.co/fintanlabs/Fintan-9B
- GGUF del modelo base incluido: https://huggingface.co/jstarks/Fintan-9B-Weight-Space-Programming/blob/main/gguf/Qwen3.5-9B-Q4_K_M.gguf
- Licencia: https://huggingface.co/jstarks/Fintan-9B-Weight-Space-Programming/blob/main/LICENSE
