# mseo3/klear8b-planswap-rl-v12-s10

## Resumen

klear8b-planswap-rl-v12-s10 es un checkpoint de ajuste fino por aprendizaje por refuerzo (RL) derivado de la familia Qwen3, publicado por el usuario mseo3 en Hugging Face. El modelo parte del checkpoint de DPO mseo3/klear8b-planswap-rfdpo-v1-s60 y aplica una etapa de RL con GRPO sobre puntos de entrenamiento de DAPO-Math, con el objetivo especifico de mejorar el seguimiento de planes y evitar la repeticion de lineas de plan en razonamientos matematicos de varios pasos. El nombre "planswap" hace referencia a la manipulacion forzada de la linea de plan (propia, SKIP o ajena) durante el entrenamiento.

Con 8.190.735.360 parametros totales (aproximadamente 8,2 mil millones) y pesos en safetensors, se trata de un modelo de escala media orientado a razonamiento y matematicas. La model card describe con detalle el procedimiento de RL: 64 puntos por paso, 8 muestras por punto, presupuesto de respuesta de 30.463 tokens, penalizacion de repeticion a nivel de token y una divergencia KL de 0,001 respecto al checkpoint de partida. Es un artefacto de investigacion muy especifico, no un modelo de proposito general pulido.

La relevancia de esta ficha es limitada pero concreta: documenta una tecnica de RL centrada en el control de la estructura del razonamiento (lineas de plan y su continuacion) sobre una base Qwen3. No hay datos publicados de benchmarks, descargas ni adopcion, por lo que debe evaluarse como un checkpoint experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (presupuesto de respuesta de 30.463 tokens en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es una copia en bf16 (conversion exacta `.to(bf16)` desde un guardado en fp32) de un checkpoint Qwen3 de aproximadamente 8,2 mil millones de parametros. La model card no detalla la arquitectura interna mas alla de la etiqueta qwen3; no se especifica si emplea atencion completa, atencion lineal ni configuracion MoE, por lo que esos datos quedan como no disponibles.

El entrenamiento consiste en una unica etapa de RL (v12, "centralia", diciembre de 2026) que arranca desde el checkpoint de DPO mseo3/klear8b-planswap-rfdpo-v1-s60, que actua como referencia de KL y ancla de cierre, con optimizador nuevo. Los datos son puntos de entrenamiento de DAPO-Math: la linea de plan k de rollouts de RL v7 s60, antes de cualquier plan repetido, con un plan forzado que puede ser propio, SKIP (el siguiente propio) o ajeno (el de otro problema), en posicion temprana, media o tardia. Cada punto genera 8 muestras; 4 de 8 continuan hasta el final de la solucion dentro de un presupuesto de 30.463 tokens y el resto se detiene tras el paso forzado. La puntuacion del paso combina el seguimiento y la etiqueta de fin de paso de un juez G1 (DONE 1, UNDER 0,5, OVER 0,5, OFF 0), y el resultado sobre los tokens de continuacion se evalua con GRPO entre las muestras continuadas del punto, escalado por longitud (`min(1, 1100/n)` por token). Se aplica una penalizacion de repeticion local de -1 por token (maximo 1100 por muestra) sobre lineas de plan reabiertas (identicas o con Jaccard de palabras > 0,8) y sobre sus cuerpos cuando repiten parrafos anteriores. La KL es de 0,001 (`low_var_kl`) respecto al inicio, con perdida media por token, 64 puntos por paso y learning rate de 5e-6. El paso global alcanzado es 10.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con enfasis en problemas matematicos (base DAPO-Math).
- Seguimiento estructurado de planes: el entrenamiento refuerza el respeto a la linea de plan forzada y la transicion correcta al siguiente paso.
- Mitigacion de repeticion: penalizacion explicita contra la reapertura de lineas de plan y parrafos ya emitidos.
- Razonamiento con etiquetas think (modo de pensamiento heredado de la base Qwen3, segun la model card).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al patron de plan y continuacion entrenado; no se documentan capacidades de agente.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion en RL para razonamiento: reproducir o comparar la etapa de RL v12 frente al checkpoint de DPO de partida, midiendo la tasa de repeticion de lineas de plan en problemas de matematicas.
- Generacion de soluciones matematicas con estructura de plan explicita: el modelo esta entrenado para emitir una linea de plan y continuar hasta la respuesta final en caja, lo que encaja en pipelines de evaluacion tipo DAPO-Math.
- Estudio de robustez ante planes ajenos: util para analizar como reacciona un modelo cuando se le fuerza un plan que no es el suyo, escenario relevante en evaluacion de fidelidad al razonamiento.
- Control de repeticion en decodificacion larga: su entrenamiento con penalizacion token-local lo hace candidato para experimentos sobre degeneracion en generaciones de decenas de miles de tokens.
- Base para posteriores etapas de ajuste: al ser un checkpoint intermedio con optimizador reiniciado, sirve como punto de partida documentado para nuevas rondas de RL o DPO.
- Analisis de jueces automaticos: el uso de un juez G1 con rubrica de fin de paso permite estudiar la concordancia entre jueces y etiquetas humanas en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) en bf16 con contexto moderado; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF (no se proporcionan ficheros convertidos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-rl-v12-s10 | 8,19 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3-8B (base de referencia) | ~8 B | no disponible en esta ficha | no disponible | Hugging Face |
| mseo3/klear8b-planswap-rfdpo-v1-s60 (checkpoint previo) | ~8 B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado; la comparativa se limita a parametros y procedencia.

## Limitaciones y advertencias

- Modelo experimental de investigacion: sin benchmarks, sin descargas y sin licencia declarada; no apto para produccion sin evaluacion propia.
- Licencia no disponible: no puede asumirse uso comercial permitido; debe consultarse al autor.
- Idiomas no declarados: el soporte multilingue es incierto.
- Riesgo de alucinacion inherente a la generacion de texto y al razonamiento matematico; el entrenamiento con GRPO sobre respuestas finales no elimina errores de calculo.
- Sesgos: no documentados, pero heredados de los datos de preentrenamiento de la base Qwen3.
- El ajuste esta muy especializado en el formato de plan y en DAPO-Math; el rendimiento fuera de ese dominio puede degradarse.
- La model card advierte de que la copia en fp32 puede no conservarse; solo se garantiza la version bf16.
- La integridad de los ficheros depende de MANIFEST.md5, subido en ultimo lugar; conviene verificarlo antes de usar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s10
- Checkpoint de partida (DPO): https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s60
