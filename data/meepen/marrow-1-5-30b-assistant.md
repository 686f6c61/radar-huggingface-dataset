# meepen/Marrow-1.5-30B-assistant

## Resumen

Marrow-1.5-30B-assistant es un modelo borrador (drafter) para decodificacion especulativa de tipo DFlash-2, con 2,77 mil millones de parametros en BF16, disenado para acelerar la inferencia de su modelo objetivo `meepen/Marrow-1.5-30B`. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo grande verifica, reduciendo la latencia de generacion sin alterar la distribucion de salida del modelo objetivo.

Lo desarrolla el usuario `meepen` como un fine-tune del drafter `meta-models/Muse-Glimmer-1.5-30B-assistant`, adaptado especificamente al objetivo Marrow-1.5-30B mediante destilacion on-policy. La arquitectura es un block drafter no causal de 5 capas con ventana deslizante y un mecanismo `CandidateSelector`, orientado a textos de roleplay, escritura creativa y prosa.

Su relevancia radica en que la decodificacion especulativa es una de las tecnicas mas efectivas para mejorar el throughput en produccion, y este drafter esta especializado en el dominio conversacional de su modelo objetivo, donde los borradores genericos suelen tener tasas de aceptacion bajas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block drafter no causal de 5 capas con ventana deslizante y `CandidateSelector` (DFlash-2) |
| Parametros totales | 2.772.159.744 (2,77B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16; el modelo objetivo admite cuantizaciones) |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (81 tensores BF16 en `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 de 5 capas no causales con atencion de ventana deslizante por bloques y un modulo `CandidateSelector` que filtra los candidatos propuestos. Se entrena para predecir bloques de tokens que el modelo objetivo verificara en paralelo, lo que permite generar varios tokens por paso de verificacion.

El entrenamiento consistio en destilacion on-policy con KL suave sobre el top-32 y entropia cruzada codiciosa (greedy CE), usando LoRA de rango 64 que se fusiono limpiamente en el safetensors canonico de 81 tensores BF16, manteniendo congeladas las normas y los codebooks. El dataset consta de 1.934 secuencias on-policy generadas directamente por `meepen/Marrow-1.5-30B`: 1.634 de roleplay multi-turno y un turno, y 300 no pertenecientes a roleplay.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos para verificacion por el modelo objetivo Marrow-1.5-30B.
- Especializacion en roleplay multi-turno y escritura creativa/prosa.
- Buen rendimiento tambien en dominios no-RP (explicaciones, codigo y matematicas) segun las metricas publicadas.
- Integracion con vLLM mediante el metodo `dflash` y `num_speculative_tokens=15`.
- No es un modelo de chat autonomo: no genera respuestas finales por si mismo.
- No dispone de tool calling, vision, audio ni modo de razonamiento propio; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: se configura como modelo especulativo junto a Marrow-1.5-30B para reducir la latencia por token en despliegues de chat, aprovechando la configuracion `dflash` con 15 tokens especulativos.
- Servicios de roleplay y narrativa interactiva: al estar destilado sobre secuencias de roleplay multi-turno, ofrece tasas de aceptacion superiores (2.700 frente a 2.515 en validacion multi-turno a T=0.7) que un drafter generico en este dominio.
- Generacion de prosa y escritura creativa asistida: el drafter mantiene la coherencia de bloques en textos largos, acelerando la generacion de parrafos extensos.
- Chatbots conversacionales multi-turno con contexto largo: los datos de validacion incluyen escenarios con 4k de contexto, donde el drafter mantiene una aceptacion de 2.341 en RP multi-turno.
- Reduccion de costes de GPU en endpoints compatibles: al aumentar el throughput por GPU, permite servir mas peticiones simultaneas en el mismo hardware.
- Evaluacion de pipelines de decodificacion especulativa: sirve como caso de estudio para comparar estrategias de destilacion on-policy de borradores frente a borradores base (Muse-Glimmer-1.5-30B-assistant).

## Benchmarks y rendimiento

Comparativa de aceptacion (tokens aceptados por paso) con el modelo objetivo `meepen/Marrow-1.5-30B`:

| Dominio | Muse-Glimmer-1.5-30B-assistant | Marrow-1.5-30B-assistant | Delta |
|---|---|---|---|
| Multi-turn RP (T=0.7, esperado) | 2.515 | 2.700 | +7.4% |
| Multi-turn RP (greedy) | 2.463 | 2.603 | +5.7% |
| No-RP (greedy) | 5.853 | 5.847 | -0.1% |
| Overall (T=0.7, esperado) | 4.161 | 4.249 | +2.1% |

Validacion en vivo con vLLM (`num_speculative_tokens=15`, `reasoning_effort="low"`):

| Grupo | Muse-Glimmer-1.5-30B-assistant | Marrow-1.5-30B-assistant |
|---|---|---|
| No-RP (explain, code, math, T=0.0) | 4.267 | 4.303 |
| Cold-start 1-turn RP (T=0.7) | 2.100 | 2.105 |
| Multi-turn RP con 4k de contexto (T=0.7) | — | 2.341 |

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 5,5 GB en BF16 (tamano del repositorio), mas la memoria del modelo objetivo Marrow-1.5-30B.
- El drafter por si solo cabe en GPUs de consumo (RTX 4090, 24 GB) junto con el modelo objetivo solo si este se cuantiza; en precision completa el conjunto requiere GPUs de datacenter.
- GPUs recomendadas para el conjunto completo: A100 80GB, H100, o configuraciones multi-GPU.
- Despliegue: vLLM con `--speculative-config '{"method":"dflash","model":"meepen/Marrow-1.5-30B-assistant","num_speculative_tokens":15}'`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado cifras absolutas de latencia o tokens por segundo; solo tasas de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Licencia | Notas |
|---|---|---|---|---|
| Marrow-1.5-30B-assistant | 2,77B | Drafter DFlash-2 | Apache-2.0 | Destilado sobre Marrow-1.5-30B; mejor aceptacion en RP multi-turno |
| Muse-Glimmer-1.5-30B-assistant | No disponible | Drafter DFlash-2 | No disponible | Drafter base; menor aceptacion en RP (2.515 frente a 2.700) |
| Marrow-1.5-30B | No disponible | Modelo objetivo | No disponible | Modelo generativo al que sirve el drafter |

## Limitaciones y advertencias

- No es un modelo autonomo: usarlo sin el modelo objetivo Marrow-1.5-30B no produce respuestas utiles.
- Su rendimiento en dominios no-RP es practicamente identico al drafter base (-0,1% en greedy), por lo que la mejora se concentra en roleplay y prosa.
- Los datos de aceptacion son escasos (80 escenas, 640 bloques) y no se han publicado resultados en benchmarks estandar como MMLU o HumanEval.
- La licencia Apache-2.0 es permisiva para uso comercial, pero el modelo objetivo y el drafter base tienen licencias no especificadas en la informacion disponible; conviene verificarlas antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que carece de validacion comunitaria.
- Soporte multilingue declarado para seis idiomas, pero el entrenamiento se centro en datos on-policy de roleplay, sin garantias de calidad en idiomas distintos del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/meepen/Marrow-1.5-30B-assistant
- Modelo objetivo: https://huggingface.co/meepen/Marrow-1.5-30B
- Modelo base del drafter: meta-models/Muse-Glimmer-1.5-30B-assistant (sin URL directa en la informacion disponible)
