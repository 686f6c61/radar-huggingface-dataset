# ahrazzle/caelis-v1

## Resumen

Caelis v1 es un modelo de extracción de características de 174.999 parámetros desarrollado por ahrazzle (Moissanite Labs / Foundation-0) y publicado bajo licencia Apache 2.0. No es un modelo de generación de texto: está diseñado específicamente para razonamiento relacional y emparejamiento de estructuras sobre vectores, grafos y operadores, con independencia de la notación, rotación o escala en que se presenten los datos.

Su propuesta técnica se basa en una arquitectura hiperesférica que opera de forma nativa sobre la esfera unidad y combina elevaciones triangulares de tres cuerpos mediante el determinante de Cayley-Menger, transporte ortogonal Woodbury-Cayley y mezcla isotrópica Walsh-Hadamard. El objetivo es resolver leyes de tres cuerpos, como la asociatividad algebraica, donde los modelos de atención por pares chocan con el límite de expresividad de 1-WL.

Es relevante ahora porque demuestra una invariancia de gauge exacta (SO(d) y escala positiva) verificada empíricamente y respaldada por 177 teoremas en Lean 4.36.0 con conjuntos de axiomas vacíos, algo poco habitual en modelos publicados. Su tamaño extremadamente reducido y su bajo consumo energético medido (0,008093 J/consulta en NVIDIA A10) lo sitúan como una prueba de concepto arquitectónica más que como un modelo de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperesférica relacional con 3 etapas triangulares (lift bilineal de 2 saltos + 2 bloques Cayley-Menger de 3 cuerpos), sin embeddings posicionales |
| Parametros totales | 174.999 (771.604 bytes en `model.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la model card solo reporta evaluación en FP32 y BF16 en el baseline) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code` en transformers) |

## Arquitectura y entrenamiento

Caelis v1 es una arquitectura desde cero que opera sobre la esfera unidad S^(d-1). Consta de tres etapas relacionales: una capa Layer-0 agnóstica a la tarea y S_L-equivariante que realiza un lift triangular bilineal existencial de 2 saltos (`tanh(2 * sum_k ...)` sobre contracciones salientes, de fuente compartida y de destino compartido) que alimenta un stem de conjunción SwiGLU; a continuación, dos bloques esféricos de tres cuerpos Cayley-Menger que calculan el determinante factorizado det G_ijk >= 0 y el producto triple cíclico p_ijk = g_ij g_jk g_ki sin materializar tensores de 5 dimensiones. El transporte ortogonal Woodbury-Cayley aplica cambios que preservan la longitud a cada vector a partir de unas pocas matrices pequeñas, y la mezcla Walsh-Hadamard es exactamente reversible.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. Sí se documenta que las afirmaciones de invariancia y del determinante están respaldadas por 177 de 177 teoremas verificados en Lean 4.36.0 con conjuntos de axiomas literalmente vacíos y sin dependencias externas. La invariancia de gauge se midió con una deriva máxima de logits en FP32 de 1,07e-6 sobre 32 rotaciones de Haar en SO(8) y rescalados positivos de varios órdenes de magnitud, con una deriva media de órbita en held-out de 9,15e-9 y una tasa de cambio de predicción de 0,0000.

## Capacidades

- Emparejamiento de estructuras y razonamiento relacional sobre vectores, grafos y operadores.
- Detección de leyes de tres cuerpos, como la asociatividad algebraica (a * b) * c = a * (b * c).
- Invariancia exacta frente a rotaciones SO(d), rescalados positivos y renombrado de coordenadas o bases.
- Extracción de características (pipeline `feature-extraction`), no generación de texto.
- Evaluación de si un sistema ha aprendido un patrón o solo ha memorizado su notación superficial.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de agente; el razonamiento relacional es de 2 saltos más contracciones de tres cuerpos.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Verificación de reglas algebraicas en pipelines de razonamiento simbólico: el modelo compara relaciones de tres cuerpos directamente, por lo que puede comprobar asociatividad o cierres triangulares sobre representaciones vectoriales sin depender de la notación empleada.
- Detección de memorización frente a generalización en modelos de IA: al evaluar con rotaciones, rescalados y renombrados, Caelis sirve como sonda para medir si otro sistema ha aprendido la estructura subyacente o solo la forma superficial.
- Emparejamiento de grafos y estructuras en datos científicos: su lift triangular de 2 saltos permite comparar subestructuras donde un nodo intermedio compartido engaña a los métodos por pares.
- Análisis de operadores y transformaciones en álgebra computacional: el producto triple cíclico y el determinante de Cayley-Menger factorizado permiten extraer invariantes geométricos de configuraciones de puntos.
- Pruebas de robustez de gauge en sistemas de representación: con deriva medida de 1,07e-6 en FP32, es adecuado como referencia para validar que una codificación es invariante a rotaciones y escalas.
- Investigación en arquitecturas eficientes: con 174.999 parámetros y 0,008093 J por consulta en NVIDIA A10, sirve como banco de pruebas de bajo coste para estudiar alternativas a la atención por pares.
- Validación formal de componentes algebraicos: los 177 teoremas en Lean 4.36.0 permiten reutilizar las demostraciones como base verificada en proyectos que necesiten garantías formales de invariancia.

## Benchmarks y rendimiento

| Modelo | E1 (asociatividad) | E2 | E3 | Media OOD |
|---|---|---|---|---|
| Caelis v1 (checkpoint unificado) | 0,9750 | 1,0000 | 0,9969 | 0,9906 |
| Caelis v1 (por semillas, 3 seeds) | 0,9583 | 1,0000 | 1,0000 | 0,9861 |
| Baseline Stage-1 por pares | 0,6104 | no disponible | no disponible | no disponible |
| Baseline B0 (transformer de tokens discretos) | no disponible | no disponible | no disponible | 0,3184 |
| Baseline B1 (euclídeo) | no disponible | no disponible | no disponible | 0,2549 |
| Baseline B2 (google/gemma-4-E2B-it BF16 zero-shot) | no disponible | no disponible | no disponible | 0,2656 |

Diferencia reportada frente al mejor baseline: +72,05 puntos porcentuales de precisión OOD. Energía medida por consulta en NVIDIA A10: 0,008093 J para Caelis v1 frente a 8,763784 J para un LLM de 2B (factor 1.082,9x), con telemetría NVML a ~49 Hz.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en FP32 (771.604 bytes en `model.safetensors`); el consumo real vendrá determinado por los tensores de activación de la tarea.
- GPU recomendadas: la evaluación se realizó en NVIDIA A10; por tamaño, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB libres, incluidas RTX 4090, RTX 3090 y GPUs de gama de entrada.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo requiere `custom_code`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta energía por consulta (0,008093 J) en NVIDIA A10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelis v1 | 174.999 | no disponible | 0,9906 (media OOD) | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it (BF16, zero-shot) | ~2B (según nomenclatura) | no disponible | 0,2656 | no disponible en la información | Hugging Face |
| Baseline B0 (transformer de tokens discretos) | no disponible | no disponible | 0,3184 | no disponible | no disponible |
| Baseline B1 (euclídeo) | no disponible | no disponible | 0,2549 | no disponible | no disponible |

No se dispone de comparativas con otros modelos de la misma categoría (extracción de características con invariancia de gauge) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de generación de texto general: la model card lo declara explícitamente como no apto para ese uso.
- Solo soporta inglés según los metadatos del Hub.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con entradas largas.
- Requiere `custom_code` y `trust_remote_code=True` en transformers, lo que implica ejecutar código del autor.
- Los benchmarks reportados corresponden a tareas sintéticas de razonamiento relacional (E1, E2, E3) y no a evaluaciones generales como MMLU o HumanEval; no hay evidencia de rendimiento fuera de ese dominio.
- Riesgo de alucinación: no aplica en el sentido habitual al no generar texto libre, pero no se documentan garantías de calibración en dominios distintos al entrenado.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre datos de entrenamiento impide evaluar riesgos de sesgo o procedencia.
- El número de descargas (186) y likes (1) indica una adopción muy limitada; no hay evidencia de uso en producción.
- La evaluación energética se realizó en una única GPU (NVIDIA A10); no se reportan mediciones en otros hardware.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/caelis-v1
- Checkpoint relacionado: https://huggingface.co/ahrazzle/Caelis-v1-CayleyMenger-mlabs
- Colección: https://huggingface.co/collections/ahrazzle/frontier-architecture-pocs
- GitHub: https://github.com/Foundation-0/continuum
- Licencia: https://huggingface.co/ahrazzle/Caelis-v1-CayleyMenger-mlabs/blob/main/LICENSE
