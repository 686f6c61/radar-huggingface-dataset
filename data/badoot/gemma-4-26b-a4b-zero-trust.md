# badoot/gemma-4-26b-a4b-zero-trust

## Resumen

gemma-4-26b-a4b-zero-trust es un ajuste fino (fine-tune) del modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario badoot en el contexto de la competicion White Circle Halo. El modelo esta orientado a un paradigma de "zero trust" (confianza cero) aplicado al uso gobernado de herramientas (tool use) y a tareas de seguridad defensiva (blue team), con un enfasis explicito en la robustez frente a instrucciones maliciosas y en la seguridad de la IA.

Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura Gemma 4, con aproximadamente 25.800 millones de parametros totales segun los pesos en safetensors. El nombre "A4B" sugiere una configuracion de mezcla de expertos (MoE) con parametros activos reducidos, aunque el dato exacto de parametros activos no se especifica en la informacion disponible. El modelo se distribuye bajo licencia Gemma y acceso restringido (gated) en Hugging Face.

Su relevancia reside en el entrenamiento con tecnicas de alineacion reforzada (GRPO y SMPO) sobre conjuntos de datos propios orientados a seguridad, y en la publicacion de un resultado de validacion en episodios disjuntos de uso de herramientas gobernado (92,92 % de tasa de exito en el conjunto de test). Esta pensado para escenarios donde el modelo debe operar con herramientas externas bajo politicas estrictas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), presumiblemente MoE segun nomenclatura A4B; detalle exacto no disponible |
| Parametros totales | 25.805.936.206 (~25,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma (licencia de Google para la familia Gemma) |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Modalidad | image-text-to-text (entrada de imagen y texto) |
| Tamano del repositorio | 51,6 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un modelo base multimodal de la familia Gemma 4 que procesa entradas de imagen y texto y genera texto. La nomenclatura "26B-A4B" del modelo base indica una arquitectura de mezcla de expertos con aproximadamente 26 mil millones de parametros totales y un subconjunto de parametros activos por token (el valor exacto de activos no se detalla en la informacion disponible). El ajuste fino conserva la estructura del modelo base y anade especializacion en uso gobernado de herramientas y seguridad.

El entrenamiento combina varias fases de ajuste supervisado (SFT) y aprendizaje por refuerzo. Los datasets referenciados en la model card incluyen badoot/zero-trust-gemma4-sft, badoot/zero-trust-gemma4-smpo, badoot/zero-trust-gemma4-sft-v4, badoot/zero-trust-gemma4-smpo-v4, badoot/zero-trust-gemma4-offline-grpo, badoot/zero-trust-gemma4-rl, asi como conjuntos de evaluacion badoot/zero-trust-gemma4-sft-holdout-forged y badoot/zero-trust-gemma4-ood-eval. Las tecnicas citadas en las etiquetas son GRPO (Group Relative Policy Optimization) y SMPO, aplicadas presumiblemente para reforzar comportamientos seguros y el cumplimiento de politicas en la invocacion de herramientas. No se especifica el numero de tokens de entrenamiento ni la composicion detallada de los datasets en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto).
- Uso gobernado de herramientas (tool use / function calling) bajo politicas de "zero trust", con enfasis en la validacion de invocaciones.
- Razonamiento multi-paso orientado a tareas de seguridad defensiva (blue team).
- Capacidades de seguridad de IA: resistencia a instrucciones maliciosas y a entradas manipuladas (prompt injection, segun la orientacion del dataset "forged").
- Entrenamiento especifico con GRPO y SMPO para alinear el comportamiento en escenarios de riesgo.
- Soporte multilingue limitado al ingles (unico idioma declarado).
- Integracion con la libreria transformers y compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Automatizacion de agentes con herramientas externas en entornos sensibles: el modelo puede invocar APIs y funciones siguiendo una politica de confianza cero, validando cada paso antes de ejecutar acciones, lo que encaja en pipelines donde una invocacion erronea tiene coste alto.
- Moderacion y defensa frente a prompt injection: su entrenamiento con conjuntos "forged" y de evaluacion fuera de distribucion (OOD) lo hace adecuado para detectar y neutralizar instrucciones maliciosas embebidas en entradas de usuario o documentos.
- Asistentes de seguridad (blue team): analisis de alertas y triaje de incidentes donde el modelo debe razonar sobre evidencia y decidir si invoca herramientas de respuesta sin asumir que las entradas son fiables.
- Validacion de flujos de tool calling en produccion: uso como componente de referencia para comparar el comportamiento de agentes frente a politicas de seguridad antes de desplegarlos.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer y razonar sobre contenido visual (capturas, formularios) y combinar esa informacion con texto para tareas de verificacion.
- Investigacion en alineacion y RL: los datasets y metodos (GRPO, SMPO) publicados permiten reproducir y estudiar tecnicas de refuerzo aplicadas a seguridad, util para equipos que investigan robustez de agentes.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index son los siguientes. Se trata de datos no verificados de forma independiente (verified: false).

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Zero-Trust Governed Tool Use (160 episodios disjuntos, 3 semillas) | badoot/zero-trust-gemma4-rl (test) | Held-Out Pass Rate (accuracy) | 92,92 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8 mil millones de parametros en precision completa (bf16/fp16) se requieren aproximadamente 52 GB solo para los pesos, mas memoria para el contexto y las activaciones. En cuantizacion de 8 bits el requisito baja a unos 26-28 GB; en 4 bits, a unos 14-16 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- GPU recomendadas: A100 (40/80 GB) o H100 para precision completa y contextos largos; en consumer, una RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva y contexto reducido.
- Cabe en consumer GPU: de forma ajustada y unicamente con cuantizacion de 4 bits; no en precision completa.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| badoot/gemma-4-26b-a4b-zero-trust | ~25,8 B | no disponible | Gemma | Restringido (gated) | Fine-tune especializado en zero trust y tool use |
| google/gemma-4-26B-A4B-it | ~26 B (A4B) | no disponible | Gemma | Disponible | Modelo base multimodal del que deriva |
| Otros fine-tunes de seguridad sobre Gemma 4 | no disponible | no disponible | Gemma | Variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El unico resultado de rendimiento es autodeclarado y no verificado de forma independiente (verified: false); debe tratarse con cautela.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud de contexto no se especifica, lo que impide planificar su uso en tareas de contexto largo sin pruebas previas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el entrenamiento en seguridad no elimina este comportamiento.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Gemma 4 hereda los sesgos del modelo base.
- Licencia Gemma: impone condiciones de uso (incluidas restricciones de uso comercial y politicas de uso aceptable de Google) que deben revisarse antes de un despliegue en produccion.
- Acceso restringido: requiere aceptar las condiciones en Hugging Face, lo que anade friccion a la integracion automatizada.
- No se distribuyen pesos cuantizados oficiales, lo que complica el despliegue en hardware limitado.
- El enfasis en seguridad y "zero trust" no exime de implementar controles externos de validacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/badoot/gemma-4-26b-a4b-zero-trust
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset SFT: https://huggingface.co/datasets/badoot/zero-trust-gemma4-sft
- Dataset SMPO: https://huggingface.co/datasets/badoot/zero-trust-gemma4-smpo
- Dataset SFT v4: https://huggingface.co/datasets/badoot/zero-trust-gemma4-sft-v4
- Dataset SMPO v4: https://huggingface.co/datasets/badoot/zero-trust-gemma4-smpo-v4
- Dataset offline GRPO: https://huggingface.co/datasets/badoot/zero-trust-gemma4-offline-grpo
- Dataset RL (evaluacion): https://huggingface.co/datasets/badoot/zero-trust-gemma4-rl
- Dataset holdout forged: https://huggingface.co/datasets/badoot/zero-trust-gemma4-sft-holdout-forged
- Dataset OOD eval: https://huggingface.co/datasets/badoot/zero-trust-gemma4-ood-eval
