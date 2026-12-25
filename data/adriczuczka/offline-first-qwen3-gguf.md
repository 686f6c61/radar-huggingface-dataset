# adriczuczka/offline-first-qwen3-gguf

## Resumen

Offline-First Qwen3 GGUF es un ajuste fino del modelo Qwen/Qwen3-1.7B de Alibaba, publicado por el desarrollador adriczuczka en Hugging Face. El objetivo del proyecto es ofrecer un modelo destilado y cuantizado en formato GGUF que pueda ejecutarse íntegramente en el dispositivo (móvil, portátil o edge) sin conexión a internet, cubriendo tareas de borrador local, formulación de consultas de búsqueda con privacidad, síntesis de respuestas de un solo campo y chat multi-turno.

La versión más reciente, 1.7b-v3.0, se entrenó con 7.969 filas auditadas mediante LoRA SFT en bf16 (max_seq_length=2048) seguido de 200 pasos de GRPO, sobre el modelo base Qwen3-1.7B (1.720.574.976 parámetros). El repositorio incluye pesos GGUF en cuantizaciones Q4_K_M (imatrix) y Q6_K, junto con un calibrador JSON de menos de 1 ms por elemento para estimación de incertidumbre.

Su relevancia actual radica en que combina un modelo de 1,7B parámetros (apto para hardware de consumo y móviles) con un pipeline offline-first que reporta tasas de fuga de PII del 0,0 % y errores silenciosos del 0,0 % en sus suites de evaluación internas, lo que lo hace atractivo para despliegues con requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con LoRA SFT + GRPO |
| Parametros totales | 1.720.574.976 (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (max_seq_length durante el SFT); contexto nativo de Qwen3-1.7B no especificado en la ficha |
| Tipos de cuantizacion | Q4_K_M (imatrix) y Q6_K |
| Idiomas soportados | en (inglés, según metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.720.574.976 parámetros con licencia Apache-2.0. Sobre esta base, el autor realizó un ajuste fino supervisado (LoRA SFT) en precisión bf16 con una longitud máxima de secuencia de 2048 tokens, empleando 7.969 filas auditadas. La composición del dataset incluye 3.500 filas destiladas de profesores open-weight con licencia Apache-2.0/MIT, ancladas en fragmentos reales de búsquedas de Google con ruido; 1.616 sondas de puntos ciegos del modelo base; seguimientos multi-turno; y ejemplos de síntesis de un solo campo denominada online_direct.

Tras el SFT se aplicó un entrenamiento de refuerzo con GRPO durante 200 pasos, con un coeficiente de divergencia KL de 0,045 y sin colapso reportado. Un componente diferenciador del proyecto es el calibrador JSON asociado (v30_1_7b_grpo_q4km_calibrator.json), entrenado sobre predicciones out-of-fold con N=400, que alcanza una calibración ECE adaptativa de 0,0008, un AUROC de 1,0000 y un coste de inferencia de 0,0037 ms por elemento, permitiendo estimar la confianza de las respuestas en menos de 1 ms. El autor denomina a esto "Plan-First" y "1-field synthesis", mecanismos orientados a reducir errores silenciosos en entornos sin conexión.

## Capacidades

- Generación de texto en inglés orientada a tareas de redacción local (drafting) en dispositivos.
- Formulación de consultas de búsqueda con filtrado de privacidad ("blind search queries"), evitando la exposición de PII.
- Síntesis de respuestas en un solo campo (online_direct) para rutas rápidas en línea.
- Razonamiento multi-paso y conversaciones multi-turno para chat local en móvil.
- Abstención ante temas fuera de dominio y detección de contradicciones en premisas (reportado al 100 % en la suite v3_ux_dev).
- Validación de esquemas de salida (100 % de esquema válido en v1_ood_dev).
- Integración con recuperación BM25 (recall@3 del 100 % en las suites reportadas).
- Estimación de incertidumbre mediante calibrador externo con ECE muy baja.
- Capacidad de planificación previa ("Plan-First") antes de ejecutar acciones.
- No se reporta soporte de tool calling nativo, visión, audio ni otras modalidades distintas de texto.

## Casos de uso

- Borrador de texto en dispositivos móviles sin conexión: el modelo puede generar borradores localmente gracias a su tamaño de 1,7B y su formato GGUF Q4_K_M (1,1 GB), sin necesidad de enviar datos a la nube.
- Búsqueda con privacidad en aplicaciones sensibles: el modelo reescribe consultas de usuario eliminando PII antes de enviarlas al buscador, con un 0,0 % de fuga de PII reportado en las suites de evaluación del autor.
- Chat multi-turno en movilidad: la ventana de 2048 tokens permite mantener conversaciones de varios turnos en un endpoint local sin servidor remoto.
- Filtrar y reconciliar resultados de búsqueda: el pipeline BM25 + reconciliación del modelo (95 % de éxito en v0_dev) permite combinar fragmentos ruidosos de Google Search en respuestas coherentes.
- Asistente de campo en entornos sin conectividad (sanitario, industrial, aduanas): el modelo cabe en memoria de dispositivo y puede validar esquemas de salida, con 100 % de esquemas válidos reportados en condiciones OOD.
- Detección de contradicciones en formularios o datos de entrada: el modelo reporta detección del 100 % de contradicciones de premisa en la suite v3_ux_dev, aplicación útil en validación documental offline.
- Enrutado local con derivación (deferral) controlada: el calibrador JSON permite decidir en menos de 1 ms si la respuesta debe darse offline o derivarse a un modelo mayor en red, con solo un 5,6 % de derivaciones innecesarias reportadas.

## Benchmarks y rendimiento

| Suite | N | Resultado | Notas |
|---|---|---|---|
| v3_ux_dev | 60 | 86,7 % bruto / 91,7 % verdadero | UX, multi-turno y búsqueda ruidosa; 100 % follow-ups locales y privados; 0,0 % fuga PII; 0,0 % errores silenciosos |
| v0_dev | 100 | 91,0 % | 100 % BM25 R@3; 95 % reconciliación; ECE 0,0258 |
| v2_static_dev | 50 | 98,0 % | ECE 0,0005; 0,0 % errores silenciosos |
| v1_ood_dev | 50 | 84,0 % | 100 % esquema válido; 100 % BM25 R@3; ECE 0,0257 |
| conversational_dev | 56 | 91,1 % | 0,0 % PII; 5,6 % derivación innecesaria |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores corresponden a suites de evaluación internas del autor.

## Requisitos de hardware

- VRAM estimada en cuantización Q4_K_M (1.107.414.816 bytes, ~1,03 GiB de pesos): apto para GPU de consumo con 2 GB o más, incluidas GTX 1650, RTX 3050, RTX 4060 y similares; también cabe en móviles de gama media-alta.
- VRAM estimada en cuantización Q6_K (1.417.760.352 bytes, ~1,32 GiB de pesos): apto para GPU con 3 GB o más de VRAM; recomendable RTX 3060 (12 GB) o superiores.
- En CPU: ejecutable mediante llama.cpp y Ollama en equipos con 4 GB de RAM; el throughput depende del dispositivo y no se publica un valor concreto.
- GPU de datacenter (A100, H100) no son necesarias; el modelo está orientado a dispositivos, no a servidores.
- Opciones de despliegue: llama.cpp (formato GGUF nativo) y Ollama; el repositorio declara compatibilidad con "endpoints_compatible" para su uso vía API local. vLLM y TGI no están confirmados en la información disponible.
- Latencia: el calibrador asociado se ejecuta en 0,0037 ms por elemento, lo que permite estimación de incertidumbre por debajo de 1 ms; no se publican latencias de generación de tokens.
- Memoria total del repositorio: 15,9 GB (incluye varias cuantizaciones y artefactos históricos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| adriczuczka/offline-first-qwen3-gguf (v3.0) | 1,72 B | 2048 (SFT) | Apache-2.0 | GGUF | Ajuste específico para offline-first, PII filtrada y calibrador de incertidumbre |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible en la ficha | Apache-2.0 | safetensors | Modelo base sin cuantizar ni ajuste para offline-first |
| Qwen3-4B v1.2 (mismo autor) | 4 B (no confirmado) | no disponible | no disponible | GGUF | Variante "higher-RAM tier" del mismo proyecto, según el README |
| Otros GGUF de Qwen3-1.7B | 1,72 B | variable | Apache-2.0 | GGUF | No se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias

- Idiomas: la ficha del Hub indica únicamente inglés ("en"); no hay evidencia de capacidades multilingües en la documentación disponible.
- Ventana de contexto limitada: el ajuste se realizó con max_seq_length=2048, insuficiente para documentos largos o conversaciones prolongadas.
- Benchmarks: todos los resultados son suites internas del autor, sin datos comparativos en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que limita la comparabilidad con otros modelos.
- Datos de entrenamiento: no se detalla la composición exacta ni la proveniencia de las 7.969 filas auditadas más allá de la descripción cualitativa del README.
- Riesgo de alucinación: como cualquier modelo de 1,7B, puede generar contenido incorrecto en dominios no cubiertos por sus sondas de entrenamiento; el calibrador reduce el riesgo de errores silenciosos pero no lo elimina.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución y el cumplimiento con la licencia del modelo base Qwen3-1.7B (también Apache-2.0).
- Compatibilidad de despliegue: aunque se declara "endpoints_compatible", vLLM y TGI no están confirmados como servidores soportados.
- Tamaño del repositorio (15,9 GB) considerable para un modelo de 1,7B, debido a la acumulación de cuantizaciones y versiones previas.
- No se reportan capacidades de visión, audio, tool calling nativo ni agentes complejos en la documentación.
- Las versiones v1.4, v1.5, v2.0 y 4b-v1.2 están marcadas como "Prior Immutable Tags"; no se documentan detalles de rendimiento en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adriczuczka/offline-first-qwen3-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se encontraron otros enlaces (paper, blog, demo o repositorio adicional) en la información proporcionada.
