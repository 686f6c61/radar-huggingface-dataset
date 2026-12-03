# aptp/DaisyRose-Qwen3.6-27B-2to1

## Resumen

DaisyRose-Qwen3.6-27B-2to1 es un modelo de lenguaje multimodal (texto e imagen) obtenido mediante fusión lineal de pesos (model merging) por el usuario aptp. Combina dos tercios de RadixArk/DaisyRose-27B (un ajuste fino con RL de Qwen3.8-27B) con un tercio de Qwen/Qwen3.6-27B, siguiendo la receta del blend Qwen3.8 x Qwen3.6 de JetBrains. El objetivo declarado no es aumentar la capacidad bruta del modelo, sino reducir el sobredimensionamiento del razonamiento: DaisyRose-27B dedica cerca del 72% de sus tokens a pensar, mientras que esta fusión baja esa proporción al 53%.

El modelo mantiene la arquitectura, el tokenizador y la plantilla de chat de Qwen3.8-27B (`Qwen3_5ForConditionalGeneration`), con 27.781 millones de parámetros en pesos safetensors y licencia Apache 2.0. Su relevancia práctica reside en la eficiencia: según el benchmark interno del autor, obtiene puntuaciones ligeramente superiores a DaisyRose-27B resolviendo las mismas tareas en aproximadamente dos tercios del tiempo, lo que lo hace atractivo para agentes de investigación ejecutados en paralelo.

El caso de uso medido son agentes de código que analizan programas Windows x64 descompilados con un contexto de 112K tokens por agente. La cabeza de predicción multi-token (MTP) del merge acepta aproximadamente el 77% de los tokens borrador con 4 drafts sobre tráfico de agentes, lo que explica parte de la ganancia de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (hereda la de Qwen3.8-27B) |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 112K tokens por agente en la configuracion de evaluacion del autor; limite nativo no disponible |
| Tipos de cuantizacion | BF16 safetensors (repo principal); GGUF Q4_K_M a Q8_0; ninfer LQ4 para AMD Radeon AI PRO R9700 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, ninfer LQ4 |

## Arquitectura y entrenamiento

El modelo es el resultado de un merge lineal de pesos con mergekit: dos tercios de RadixArk/DaisyRose-27B y un tercio de Qwen/Qwen3.6-27B. DaisyRose-27B es a su vez un ajuste fino con aprendizaje por refuerzo de Qwen3.8-27B. La receta sigue el enfoque de JetBrains/Qwen3.8-3.6-27B-blend, que mezcla Qwen3.8 y Qwen3.6 al 50/50; aquí el autor ajusta la proporción a 2:1 tras comprobar que una mezcla 75/25 presentaba problemas de terminación de turno (el modelo seguía invocando una herramienta no-op después de acabar la tarea), algo que la variante 2:1 no reproduce.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO sobre el merge (los pesos fusionados heredan el ajuste RL de DaisyRose). La innovación técnica destacable es la conservación de la cabeza de predicción multi-token (MTP), que en tráfico de agentes acepta alrededor del 77% de los tokens borrador con 4 drafts. El codificador de visión también se fusiona, aunque el autor indica que la entrada de imagen no se probó. El modo de razonamiento (thinking) está activado por defecto.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento explícito (etiquetas think) y control del esfuerzo de razonamiento (low, medium).
- Razonamiento agéntico multi-paso: el benchmark del autor mide análisis autónomo de programas con hasta 90 minutos por tarea y reanudación desde un resumen cuando se llena el contexto.
- Codificación y análisis de código: lectura de pseudo-C descompilado y de ejecutables ofuscados, con verificación de hipótesis.
- Uso de herramientas (tool calling / function calling), incluyendo llamadas encadenadas dentro de un mismo turno.
- Predicción multi-token (MTP) para decodificación especulativa, con aproximadamente un 77% de aceptación de drafts.
- Entrada de imagen declarada por el pipeline (`image-text-to-text`) y por la fusión del codificador visual, aunque sin validación publicada por el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Presupuesto de razonamiento configurable en servidor (el autor usó 6144 tokens de thinking y respuestas de hasta 8K tokens).

## Casos de uso

- Agentes de investigación en paralelo: lanzar varias instancias del modelo con 112K de contexto cada una para explorar enfoques distintos sobre el mismo problema; el autor lo posiciona como el mejor modelo de 27-35B en resultados por hora, lo que abarata la exploración paralela frente a un único agente más lento y cuidadoso.
- Análisis de binarios y ingeniería inversa: el benchmark interno (48 tareas de pseudo-C descompilado y 16 ejecutables ofuscados) demuestra su idoneidad para reconstruir lógica de programas sin receta previa, con reanudación desde resumen al agotar contexto.
- Asistentes de código en pipelines de CI/CD: con tool calling y modo thinking configurable, puede integrarse en flujos de revisión automática o generación de parches donde la latencia importa y un presupuesto de razonamiento bajo reduce coste.
- Atención al cliente multi-turno: la ventana de contexto larga y el modo conversacional permiten mantener historiales extensos; conviene desactivar o limitar el thinking para respuestas rápidas.
- Automatización de tareas de razonamiento con presupuesto acotado: el control de esfuerzo de razonamiento (low/medium) y el límite de tokens de thinking permiten ajustar coste por consulta en producción.
- Despliegue en hardware AMD de gama profesional: la variante ninfer LQ4 está pensada para servir 12 agentes con 112K de contexto en una Radeon AI PRO R9700, útil en entornos con GPUs AMD en lugar de NVIDIA.
- Procesamiento de documentos con imagen: aunque no validado, el pipeline image-text-to-text permitiría entrada de capturas o diagramas junto a texto; requiere evaluación propia antes de producción.

## Benchmarks y rendimiento

Resultados del benchmark interno del autor (agentes de código sobre programas Windows x64, 90 minutos por tarea, cuantización 4-bit ninfer LQ4, esfuerzo de razonamiento low salvo indicación, 112K de contexto por agente):

| Modelo | Puntuación set principal (máx. 48) | Resueltas set difícil (de 16) | Tokens por tarea | Proporción de thinking | Minutos por tarea | Tiempo total set principal | Timeouts (90 min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| DaisyRose-Qwen3.6-27B-2to1 | 39,9 | 7 | 55K | 53% | 29 | 2h30 | 3 |
| DaisyRose-27B, esfuerzo medium | 38,7 | 3 | 73K | 73% | 45 | 3h35 | 9 |
| JetBrains/Qwen3.8-3.6-27B-blend | 37,9 | 7 | 52K | 47% | 28 | 2h25 | 4 |
| Merge DaisyRose x Qwen3.6 75/25 | 37,6 | 9 | 64K | 53% | 39 | 2h52 | 7 |
| Qwen3.8-27B | 36,9 | 4 | 64K | 71% | 43 | 3h00 | 9 |
| DaisyRose-27B, esfuerzo low | 36,2 | 4 | 73K | 72% | 49 | 3h37 | 12 |
| Merge DaisyRose x Qwen3.6 50/50 | 35,7 | 6 | 50K | 52% | 27 | 2h02 | 5 |
| Qwen3.6-27B (sin niveles de esfuerzo) | 33,6 | 3 | 68K | 51% | 44 | 3h31 | 13 |

El autor advierte que diferencias inferiores a unos 2 puntos son ruido: el 2:1 se ejecutó dos veces (39,8 y 39,9) y el blend 1:1 osciló entre 36 y 39. En la repetición con 180 minutos por tarea, el 2:1 subió a 43,0 en el set principal (23 horas-agente para las 48 tareas) frente a 44,0 de DaisyRose low (45 horas-agente). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, los 27,78B parámetros ocupan aproximadamente 55,6 GB, por lo que requiere 2 GPU de 40 GB o una de 80 GB para pesos más caché KV; en GGUF Q4_K_M el peso baja a unos 17-18 GB (estimación por tamaño de parámetros, no confirmada por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto largo; el autor validó el servicio en AMD Radeon AI PRO R9700 con la variante ninfer LQ4 y 12 agentes simultáneos de 112K de contexto.
- GPU de consumo: la variante GGUF Q4_K_M o Q5_K_M podría caber en GPUs de 24 GB (RTX 4090, RTX 3090) con contexto reducido; no hay cifras publicadas de esta configuración.
- Despliegue: transformers, vLLM y SGLang según el autor; llama.cpp mediante el repo GGUF; ninfer LQ4 para AMD R9700. No se menciona Ollama ni TGI.
- Rendimiento medido: aproximadamente 40-45 tokens por segundo por agente en la configuración del benchmark; las diferencias entre modelos provienen de la aceptación de MTP (77% con 4 drafts). Latencia y throughput agregados fuera de ese escenario: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación benchmark del autor | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| DaisyRose-Qwen3.6-27B-2to1 | 27,78B | 112K por agente (config. evaluada) | 39,9 / 48 | Apache 2.0 | HF (BF16, GGUF, LQ4) |
| RadixArk/DaisyRose-27B | 27B (aprox.) | no disponible | 38,7 (medium) / 36,2 (low) | no disponible | HF |
| JetBrains/Qwen3.8-3.6-27B-blend | 27B (aprox.) | no disponible | 37,9 / 48 | no disponible | HF |
| Qwen/Qwen3.6-27B | 27B (aprox.) | no disponible | 33,6 / 48 | no disponible | HF |
| Qwen3.8-27B | 27B (aprox.) | no disponible | 36,9 / 48 | no disponible | HF |

La comparación se limita al benchmark agéntico interno del autor; no hay datos de MMLU, HumanEval ni otras suites estándar para ninguno de los modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es "más inteligente" que DaisyRose-27B: el autor lo describe como más eficiente (resultados similares en dos tercios del tiempo), no con mayor capacidad de razonamiento.
- Mayor tasa de respuestas incorrectas rápidas: 4-5 por ejecución en el set principal (3 en menos de 45 minutos) frente a 1-2 de DaisyRose. El patrón de fallo es leer mal un detalle del código al principio, no releerlo y "verificar" con una comprobación que repite el error.
- El benchmark es interno, con 48 tareas y un único dominio (análisis de binarios Windows x64); la generalización a otras tareas no está validada.
- El codificador de visión se fusiona pero la entrada de imagen no se probó; el pipeline image-text-to-text no debe asumirse funcional sin evaluación propia.
- Idiomas soportados no declarados; el comportamiento multilingüe no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero los modelos base (DaisyRose-27B, Qwen3.8-27B) no exponen su licencia en la información disponible; conviene verificar sus términos antes de producción.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un merge de ajustes RL sin evaluación de seguridad publicada, requiere pruebas propias.
- El modo thinking está activado por defecto y consume una fracción importante de los tokens generados (53% en la configuración medida); sin límite de presupuesto el coste por consulta se dispara.
- El contexto de 112K se gestiona con reanudación desde un resumen al llenarse; no equivale a mantener 112K tokens activos en una sola pasada sin degradación.
- Diferencias inferiores a 2 puntos en el benchmark del autor son ruido estadístico; no deben usarse para decisiones finas de selección.

## Enlaces

- Repositorio principal (BF16 safetensors): https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1
- Variante GGUF para llama.cpp: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1-GGUF
- Variante ninfer LQ4 para AMD Radeon AI PRO R9700: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1-ninfer-R9700-LQ4
- Modelo base DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo base Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Receta de referencia JetBrains/Qwen3.8-3.6-27B-blend: https://huggingface.co/JetBrains/Qwen3.8-3.6-27B-blend
