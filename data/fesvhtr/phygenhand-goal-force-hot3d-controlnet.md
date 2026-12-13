# fesvhtr/phygenhand-goal-force-hot3d-controlnet

## Resumen

PGH HOT3D ControlNet es un adaptador ControlNet de 10 capas entrenado sobre el modelo de generacion de video imagen-a-video Wan-AI/Wan2.2-I2V-A14B, con un segundo modelo base declarado (brown-palm/goal-force). Lo desarrolla el usuario fesvhtr y su funcion es condicionar la generacion de video a partir de senales derivadas del dataset HOT3D, un conjunto de referencia de seguimiento de manos y objetos egocentrico. El repositorio se publico en octubre de 2026 y se actualizo en noviembre del mismo ano, con un tamano de 7,6 GB.

El modelo resuelve un problema muy concreto: aportar un mecanismo de control adicional (via ControlNet) al pipeline de Wan2.2-I2V para tareas de manipulacion de manos y objetos en primera persona, presumiblemente para investigacion en vision por computador y aprendizaje por imitacion. No es un modelo generativo autonomo, sino un adaptador que se acopla al modelo base de difusion de video.

La informacion publicada es muy escasa: la model card solo describe el proceso de entrenamiento (100 videos de HOT3D, 81 frames, 832x480, 300 pasos) y el checkpoint liberado. No hay datos de rendimiento, licencia ni idiomas declarados, por lo que muchas especificaciones quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet de 10 capas sobre un modelo de difusion de video (Wan2.2-I2V-A14B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en BF16 durante entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del checkpoint | 7,03 GiB (step-300.safetensors) |
| Tamano del repositorio | 7,6 GB |
| Resolucion de entrenamiento | 832x480 |
| Longitud de video de entrenamiento | 81 frames |

## Arquitectura y entrenamiento

El adaptador es un ControlNet de 10 capas inicializado a partir de un checkpoint oficial "step-3000" del modelo base y afinado posteriormente. Se acopla a Wan2.2-I2V-A14B, un modelo de difusion imagen-a-video, para inyectar condicionamiento adicional durante la generacion. El segundo modelo base declarado, brown-palm/goal-force, sugiere que el condicionamiento esta relacionado con senales de fuerza u objetivo ("goal-force") en tareas de manipulacion.

El entrenamiento se realizo sobre 100 videos del dataset HOT3D (bop-benchmark/hot3d) de 81 frames y resolucion 832x480. Se ejecutaron 300 pasos con batch efectivo de 4, optimizador AdamW, learning rate 1e-5 y semilla 42. El entorno de computo fueron 2 GPU H200 en BF16, con ZeRO-3 y gradient checkpointing activados. No se detalla la composicion completa del dataset ni si hubo etapas de RLHF o DPO (no aplicable en un adaptador de difusion).

## Capacidades

- Generacion de video condicionada imagen-a-video mediante el modelo base Wan2.2-I2V-A14B.
- Inyeccion de control adicional a traves de un ControlNet de 10 capas entrenado sobre senales de HOT3D.
- Condicionamiento orientado a escenas egocentricas de manos y objetos (dataset HOT3D).
- Integracion como adaptador sobre un pipeline de difusion de video existente.
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes, vision general ni audio.
- No se documenta soporte multilingue.

## Casos de uso

- Investigacion en generacion de video egocentrico: usar el ControlNet para condicionar la sintesis de secuencias de manos y objetos a partir de senales de HOT3D, util para aumentar datasets de aprendizaje por imitacion.
- Aumento de datos para seguimiento de manos: generar variaciones de video controladas que mantengan la estructura de la escena original, ampliando corpus de entrenamiento para modelos de pose de mano.
- Prototipado en robotica de manipulacion: sintetizar trayectorias visuales condicionadas para evaluar politicas de agarre antes de desplegarlas en un entorno real.
- Reproduccion de experimentos de difusion de video: al estar el checkpoint y los hiperparametros publicados, permite replicar el afinado sobre Wan2.2-I2V en entornos con H200.
- Evaluacion de tecnicas de ControlNet en video: servir como punto de partida para comparar estrategias de condicionamiento en modelos de difusion de video de gran tamano.
- Docencia y demostraciones: ilustrar como se acopla un adaptador ControlNet a un modelo base de imagen-a-video con un conjunto de datos de referencia acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 7,03 GiB, pero requiere cargar el modelo base Wan2.2-I2V-A14B (14B parametros) para funcionar.
- Entrenamiento documentado en 2 GPU H200 con BF16, ZeRO-3 y gradient checkpointing.
- VRAM estimada para inferencia: no disponible; dependera del modelo base y de la estrategia de offloading.
- GPU recomendadas: H200 o A100 para el modelo base; no se confirma que quepa en GPU de consumo (RTX 4090) sin cuantizacion agresiva y offloading.
- Opciones de despliegue: no documentadas; previsiblemente el pipeline de difusion propio de Wan2.2 junto con el cargador de ControlNet de Diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fesvhtr/phygenhand-goal-force-hot3d-controlnet | ControlNet sobre difusion de video | no disponible (10 capas) | 832x480, 81 frames | no disponible | Hugging Face |
| Wan-AI/Wan2.2-I2V-A14B | Difusion imagen-a-video | 14B (A14B) | no disponible en esta ficha | no disponible | Hugging Face |
| brown-palm/goal-force | Modelo base secundario | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card esta mayoritariamente en chino y no incluye informacion sobre sesgos, alucinacion ni limitaciones.
- Entrenado con solo 100 videos y 300 pasos: riesgo alto de sobreajuste al dominio HOT3D y baja generalizacion fuera de escenas egocentricas de manos y objetos.
- Licencia no disponible: no se puede garantizar el uso comercial; conviene contactar con el autor antes de un despliegue en produccion.
- Depende de dos modelos base (Wan2.2-I2V-A14B y brown-palm/goal-force), cuyas licencias y restricciones tambien aplican.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de generacion.
- Resolucion y longitud de video limitadas por el entrenamiento (832x480, 81 frames); no se documenta comportamiento fuera de ese rango.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni issues conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/fesvhtr/phygenhand-goal-force-hot3d-controlnet
- Modelo base principal: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Modelo base secundario: https://huggingface.co/brown-palm/goal-force
- Dataset: https://huggingface.co/datasets/bop-benchmark/hot3d
