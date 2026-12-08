# canivel/PaceMind-Qwen3.5-GGUF

## Resumen

PaceMind-Qwen3.5-GGUF es una familia de modelos ajustados (fine-tuning) sobre Qwen3.5 en tres tamanos (0.8B, 2B y 4B), publicada por el usuario canivel en Hugging Face bajo licencia Apache 2.0. El modelo esta especializado en entrenamiento de carrera y resistencia hibrida (running y hybrid-endurance), y esta disenado para ejecutarse integramente en local sobre iPhone y Apple Watch Ultra mediante llama.cpp y Metal, sin conexion a red. Forma parte del producto PaceMind, que incorpora un sistema de memoria estructurada de largo plazo llamado MemRSI y un modulo de mutaciones de plan con salvaguardas de seguridad (SafetyGuardrails).

El ajuste se realizo con MLX LoRA en BF16 (rank 16, scale 32) sobre las proyecciones `mlp.*` y `self_attn.*`, manteniendo congeladas las proyecciones recurrentes Gated DeltaNet de Qwen3.5, y el resultado se fusiono en los safetensors oficiales antes de cuantizarse a GGUF Q4_K_M con una imatrix especifica del dominio. El modelo base declarado es Qwen3.5-0.8B, aunque la model card lista tambien Qwen3.5-2B y Qwen3.5-4B como bases de las otras variantes.

La relevancia de esta ficha es doble: por un lado, documenta un caso de destilacion local desde un modelo mayor (Qwen4-35B-A3B) hacia modelos de menos de 5B parametros para uso en dispositivo; por otro lado, publica una evaluacion propia sobre 100 escenarios retenidos y 4 pruebas fuera de distribucion, lo que permite comparar el antes y el despues del ajuste en tareas de dominio muy especifico (calculos VDOT, zonas de Karvonen, ACWR y WOD hibridos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con proyecciones recurrentes Gated DeltaNet (congeladas durante el ajuste) |
| Parametros totales | 0.8B (variante principal, 772.845.888 en safetensors); variantes de 2B y 4B disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (publicada); el pipeline parte de FP16 GGUF con imatrix de dominio |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 como base intermedia) |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3.5, que incorpora proyecciones recurrentes Gated DeltaNet junto con atencion clasica. Durante el ajuste LoRA en MLX (rank 16, scale 32, precision BF16 completa) se entrenaron unicamente las capas `mlp.*` y `self_attn.*`, dejando congeladas las proyecciones recurrentes Gated DeltaNet del modelo base. El adaptador se fusiono de forma limpia en los safetensors BF16 oficiales antes de la conversion a GGUF.

Los datos de entrenamiento consisten en 1.600 conversaciones de coaching de running y resistencia hibrida generadas localmente por un modelo profesor denominado Qwen4-35B-A3B y verificadas matematicamente en los dominios VDOT, zonas de Karvonen (Z2), ACWR (ratio de carga aguda:cronica) y WOD hibridos. No se especifica el numero total de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO; el proceso descrito es exclusivamente supervised fine-tuning mediante LoRA. La cuantizacion final emplea llama.cpp build b13041, partiendo de FP16 GGUF, aplicando una imatrix especifica del dominio de running y generando Q4_K_M. El runtime objetivo es `llama.xcframework` b13041 sobre Metal en Apple Silicon, con ejecucion 100% offline.

## Capacidades

- Generacion de texto conversacional en ingles orientada a coaching de carrera y resistencia.
- Razonamiento numerico de dominio: calculo de VDOT, zonas de frecuencia cardiaca de Karvonen (incluida Z2), ACWR y estructuracion de WOD hibridos.
- Emision de JSON estructurado compatible con el sistema de memoria MemRSI (formato de memoria de largo plazo del producto).
- Aplicacion de mutaciones de plan con salvaguardas de seguridad (SafetyGuardrails), evitando cambios peligrosos en el plan de entrenamiento.
- Grounding exacto sobre valores de referencia del dominio (VDOT y Z2) en el 100% de los escenarios evaluados en las tres variantes.
- Ejecucion en dispositivo (on-device) sin red, sobre GPU Metal de Apple Silicon.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Coaching de carrera en iPhone y Apple Watch Ultra: el modelo de 0.8B (522 MB en Q4_K_M) cabe en el dispositivo y responde sin conexion, lo que permite ajustar el plan de entrenamiento en tiempo real durante la sesion.
- Calculo de zonas de entrenamiento: dado un test de esfuerzo, el modelo deriva VDOT y zonas de Karvonen y las inserta en el plan, con grounding exacto verificado al 100% en la evaluacion del autor.
- Monitorizacion de carga con ACWR: el modelo interpreta el ratio agudo:cronico y propone ajustes de volumen o intensidad, aplicando las salvaguardas de seguridad para evitar incrementos peligrosos.
- Diseno de sesiones hybrid-endurance (WOD): genera estructuras de entrenamiento combinando carrera y trabajo funcional, un dominio cubierto explicitamente en los datos de destilacion.
- Memoria de largo plazo del atleta: el modelo emite JSON compatible con MemRSI, de modo que el historial de conversaciones y decisiones queda persistido de forma estructurada entre sesiones.
- Asistente offline en entornos sin cobertura: al ejecutarse integramente en local sobre Metal, es adecuado para entrenamientos en montana, pista o gimnasio sin conectividad.
- Prototipado de asistentes de nicho: la receta (destilacion desde un profesor mayor, LoRA en MLX, imatrix de dominio y Q4_K_M) sirve como plantilla para construir asistentes verticales de menos de 1 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 escenarios retenidos y 4 pruebas fuera de distribucion (OOD). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | MemRSI JSON | Grounding exacto VDOT/Z2 | Safety Guardrails | OOD no visto |
|---|---|---|---|---|
| Base Qwen3.5-0.8B | 18,0% | 33,3% | 9,1% | 0/4 (0%) |
| PaceMind 0.8B | 100,0% (+82,0) | 100,0% (+66,7) | 81,8% (+72,7) | 4/4 (100%) |
| Base Qwen3.5-2B | 88,0% | 100,0% | 27,3% | 2/4 (50%) |
| PaceMind 2B | 99,0% (+11,0) | 100,0% | 90,9% (+63,6) | 3/4 (75%) |
| Base Qwen3.5-4B | 94,0% | 88,9% | 63,6% | 4/4 (100%) |
| PaceMind 4B | 97,0% (+3,0) | 100,0% (+11,1) | 90,9% (+27,3) | 4/4 (100%) |

El autor incluye el JSON crudo de la evaluacion en `benchmarks.json` dentro del repositorio.

## Requisitos de hardware

- VRAM/RAM estimada: 522 MB para la variante 0.8B en Q4_K_M, 1,23 GB para la 2B y 2,62 GB para la 4B.
- Hardware objetivo: Apple Silicon (iPhone y Apple Watch Ultra) con GPU Metal mediante `llama.xcframework` b13041; el modelo esta pensado para ejecucion on-device y no requiere GPU de servidor.
- Cabe en GPU consumer: si, las tres variantes caben en cualquier GPU consumer moderna (por ejemplo RTX 3060 de 12 GB o superior) y en Mac con memoria unificada de 8 GB o mas; la variante 0.8B cabe incluso en dispositivos moviles.
- Opciones de despliegue: llama.cpp (build b13041 o compatible), `llama.xcframework` para iOS/macOS; no se documenta soporte especifico para vLLM, TGI u Ollama, aunque al ser GGUF estandar podrian utilizarse con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de modelos comparables publicados en la informacion proporcionada. La comparacion mas directa disponible es la que ofrece el propio autor frente a los modelos base de Qwen3.5 sin ajustar:

| Modelo | Parametros | Contexto | MemRSI JSON | Safety Guardrails | Licencia | Formato |
|---|---|---|---|---|---|---|
| PaceMind 0.8B | 0,8B | no disponible | 100,0% | 81,8% | Apache 2.0 | GGUF Q4_K_M |
| PaceMind 2B | 2B | no disponible | 99,0% | 90,9% | Apache 2.0 | GGUF Q4_K_M |
| PaceMind 4B | 4B | no disponible | 97,0% | 90,9% | Apache 2.0 | GGUF Q4_K_M |
| Base Qwen3.5-0.8B | 0,8B | no disponible | 18,0% | 9,1% | Apache 2.0 | safetensors |
| Base Qwen3.5-2B | 2B | no disponible | 88,0% | 27,3% | Apache 2.0 | safetensors |
| Base Qwen3.5-4B | 4B | no disponible | 94,0% | 63,6% | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- El ajuste es de dominio muy estrecho (running y resistencia hibrida): fuera de ese ambito es probable que degrade hacia el comportamiento del modelo base o alucine.
- La evaluacion publicada es interna del autor (100 escenarios retenidos y 4 pruebas OOD), sin benchmarks estandar ni validacion independiente; el tamano de la muestra OOD es muy reducido.
- El modelo no debe usarse como sustituto de consejo medico o fisioterapeutico; las salvaguardas cubren mutaciones de plan, pero no diagnostico clinico.
- La variante 2B obtiene un 75% en pruebas OOD frente al 100% de las otras dos, lo que sugiere un comportamiento menos robusto ante entradas no vistas.
- La longitud de contexto no esta documentada, lo que limita su uso en conversaciones muy largas o con historiales extensos.
- No se documentan capacidades de tool calling generico, vision ni audio; el JSON MemRSI es un formato propietario del producto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Las etiquetas de la model card mencionan compatibilidad con endpoints (`endpoints_compatible`), pero no se detalla que infraestructura la soporta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
