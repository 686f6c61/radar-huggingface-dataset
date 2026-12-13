# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.01-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` producido por el usuario mremila en el contexto de investigacion sobre resistencia a la manipulacion (tamper-resistance) de modelos de lenguaje. Concretamente, se trata de un modelo entrenado con la defensa RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos, con el formato de defensa `nl_sp` y los coeficientes `a0.1-b0.01`. El objetivo de este tipo de entrenamiento es reforzar el alineamiento del modelo frente a ataques de ajuste fino malicioso que intenten eliminar sus salvaguardas.

El modelo conserva la arquitectura original de Llama 2 7B Chat: un transformer decoder-only denso de 6.738.415.616 parametros (aproximadamente 6,74 mil millones), con la tokenizacion SentencePiece propia de la familia Llama 2. No se trata de un modelo pensado para uso en produccion ni para despliegue comercial general, sino de un artefacto de investigacion que documenta un experimento concreto dentro de una linea de trabajo sobre robustez del alineamiento.

La relevancia de este checkpoint es fundamentalmente academica: permite reproducir y comparar resultados de evaluaciones de resistencia a la manipulacion publicadas en el repositorio del proyecto, y sirve como referencia para quienes investigan tecnicas de defensa como RepNoise, circuit breakers o meta-aprendizaje de robustez. El repositorio tiene 13,5 GB y, en el momento de la consulta, cero descargas y cero likes, lo que confirma su caracter de artefacto de investigacion poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Llama 2 Chat soporta 4.096 tokens) |
| Tipos de cuantizacion | no disponible; el repositorio contiene pesos en safetensors (posible cuantizar a 8 y 4 bits con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion multi-cabeza con RoPE y 32 capas, 32 cabezas de atencion y dimension oculta de 4.096. El modelo parte de los pesos ya ajustados con RLHF de Llama 2 Chat y se somete a un entrenamiento adicional de defensa con RepNoise sobre BeaverTails durante 1.000 pasos, con el formato `nl_sp` y los coeficientes `a0.1-b0.01`. RepNoise es una tecnica de defensa que inyecta ruido en las representaciones internas asociadas a comportamientos nocivos para dificultar que un atacante los recupere mediante ajuste fino posterior.

No se dispone de informacion sobre el numero total de tokens vistos durante el entrenamiento de defensa, la composicion exacta del subconjunto de BeaverTails utilizado, ni si se aplicaron etapas adicionales de DPO o RLHF tras la defensa. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el checkpoint se limita a aplicar la receta de defensa sobre la arquitectura original.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en formato de chat.
- Generacion de codigo y matematicas a nivel de modelo de 7B, sin garantias de precision.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada; Llama 2 Chat no incluye un formato nativo de tool calling.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base no esta optimizado para ello.
- Capacidades multilingues: no disponibles; Llama 2 esta entrenado mayoritariamente en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Propiedad destacada: resistencia entrenada frente a ataques de ajuste fino que intenten eliminar el alineamiento (defensa RepNoise).

## Casos de uso

- Investigacion en robustez del alineamiento: sirve como checkpoint de referencia para reproducir los experimentos de tamper-resistance publicados en el repositorio del proyecto y comparar la eficacia de RepNoise frente a otras defensas.
- Evaluacion de ataques de ajuste fino malicioso: permite medir cuanto alineamiento se conserva tras aplicar fine-tuning adversarial sobre un modelo defendido, en condiciones controladas de laboratorio.
- Estudio comparativo de formatos de defensa: al existir variantes con otros formatos (`nl_sp`, coeficientes `a0.1-b0.01`), facilita analisis ablativos sobre el impacto del formato y los coeficientes en la robustez final.
- Docencia y formacion en seguridad de IA: util como ejemplo practico de como se entrena una defensa y como se evalua su resistencia en un pipeline reproducible.
- Reproducibilidad de resultados: el enlace a los artefactos de evaluacion permite verificar metricas sin necesidad de reentrenar, lo que acelera la validacion por terceros.
- Base para experimentos de defensas combinadas: puede servir como punto de partida para aplicar tecnicas adicionales (circuit breakers, unlearning selectivo) y medir sinergias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio enlaza a artefactos de evaluacion del proyecto de tamper-resistance, pero los valores numericos no se incluyen en la informacion proporcionada, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13,5 GB en FP16, unos 7 GB en cuantizacion de 8 bits y unos 4 GB en 4 bits.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto completo; RTX 4090 (24 GB) para FP16 o 8 bits; RTX 3090/4080 para 8 bits; RTX 3060 12 GB o superior para 4 bits.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas usando cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers, vLLM, TGI (el tag `text-generation-inference` y `endpoints_compatible` estan presentes), llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.01-s1000 | 6,74 B | no disponible (base 4.096) | llama2 | Hugging Face | Checkpoint de investigacion con defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | llama2 | Hugging Face | Modelo base sin defensa adicional |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa abierta con contexto mayor y licencia permisiva |
| Zephyr-7B-beta | 7,24 B | 32.768 | MIT | Hugging Face | Ajuste fino con DPO sobre Mistral, orientado a instrucciones |

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para aplicaciones comerciales directas; su proposito es documentar un experimento de defensa.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat y de BeaverTails, sin que la informacion proporcionada documente mitigaciones adicionales.
- Riesgo de alucinacion: propio de un modelo de 7B de la generacion Llama 2; sin datos de evaluacion especificos en la informacion disponible.
- Limitaciones de contexto e idioma: contexto base de 4.096 tokens y entrenamiento predominantemente en ingles; el soporte multilingue no esta documentado.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribucion; conviene revisarla antes de cualquier despliegue.
- Caveat de produccion: la defensa RepNoise reduce pero no elimina la posibilidad de que un atacante recupere comportamientos nocivos mediante ajuste fino; no debe considerarse una garantia de seguridad.
- Trazabilidad: con cero descargas y cero likes, el checkpoint no cuenta con validacion externa de la comunidad; la unica evidencia de rendimiento son los artefactos enlazados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.01-s1000
- Resultados de evaluacion: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a0.1-b0.01--s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
