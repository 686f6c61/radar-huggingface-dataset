# Myungkyu/cosmos3_mot_robodojo_dnf_s30_cps_vf64_scratch_b64_60k_hist2_ego_ema

## Resumen

Cosmos3_mot_robodojo_dnf es un modelo de política de acción para control robótico en bucle cerrado, construido sobre Cosmos3-Nano, un modelo del mundo (world model) de vídeo desarrollado dentro del ecosistema Cosmos. Lo publica el usuario Myungkyu en Hugging Face y se ha afinado sobre el simulador RoboDojo Sim en formato LeRobot v3.0. Su función es traducir observaciones visuales y de estado en acciones de robot, apoyándose en un modelo del mundo que predice dinámica de vídeo.

La innovación principal es la separación entre el modelo de vídeo y un ActionDiT externo: la condicionalidad es unidireccional (vídeo a acción) y los horarios de ruido están desacoplados, de modo que el ruido de la acción se muestrea de forma independiente al del vídeo y el ActionDiT lee las claves y valores (K/V) de la pasada de entrenamiento de vídeo, desconectados del grafo. Esto permite reutilizar el conocimiento visual del world model sin acoplar los procesos de difusión.

El repositorio pesa 31,7 GB y contiene únicamente los pesos EMA del checkpoint final en bf16, almacenados como un checkpoint DCP de torch.distributed de un solo rango, sin estado del optimizador. Es un artefacto de investigación orientado a su carga mediante el servidor de políticas de cosmos-framework, no un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model de vídeo Cosmos3-Nano (DiT) con ActionDiT externo para política de acción; condicionalidad vídeo a acción unidireccional |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de 2 pasos según el nombre del checkpoint) |
| Tipos de cuantizacion | bf16 (pesos almacenados en bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch.distributed.checkpoint (DCP): `model/.metadata` y `model/__0_0.distcp` |
| Tamano del repositorio | 31,7 GB |
| Dataset de entrenamiento | RoboDojo Sim (LeRobot v3.0) |
| VAE asociado | Wan2.2 VAE (`Wan2.2_VAE.pth` de Wan-AI/Wan2.2-TI2V-5B) |

## Arquitectura y entrenamiento

El modelo combina un world model de vídeo Cosmos3-Nano con un ActionDiT externo. La condicionalidad es de un solo sentido: el vídeo informa la acción, no al revés. Los horarios de ruido de ambos procesos de difusión están desacoplados, de modo que el ruido de la acción se muestrea independientemente del ruido del vídeo, y el ActionDiT consume las claves y valores (K/V) de la pasada forward de entrenamiento del vídeo, que se pasan desconectados (detached) del grafo de gradientes. Esta separación permite entrenar la cabeza de acción sobre representaciones visuales congeladas en la práctica, sin propagar gradientes hacia el modelo de vídeo.

El entrenamiento se realizó sobre RoboDojo Sim en formato LeRobot v3.0, con un esquema de 60k pasos, batch de 64, historial de 2 pasos y configuración de ego. El nombre del checkpoint indica además `s30`, `cps`, `vf64` y `dnf`, parámetros internos cuya definición no se detalla en la información disponible. Los pesos publicados corresponden a la EMA (`net_ema`) del checkpoint final, convertidos a bf16 y almacenados bajo los nombres `net.*`. No se incluye estado del optimizador ni el otro conjunto de pesos del checkpoint de entrenamiento. El entrenamiento requiere un VAE Wan2.2 y un checkpoint de warm-up de vídeo, cuyas rutas aparecen como marcadores de posición en `config.yaml`.

## Capacidades

- Control robótico en bucle cerrado a partir de observaciones visuales y de estado.
- Predicción de acciones mediante un ActionDiT condicionado por las representaciones K/V del world model de vídeo.
- Modelado de dinámica de vídeo subyacente (Cosmos3-Nano) reutilizado como base de representación.
- Entrenado específicamente sobre el simulador RoboDojo Sim, por lo que su dominio es la manipulación simulada.
- Soporte de historial corto (2 pasos) según la configuración del checkpoint.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en políticas robóticas simuladas: cargar el checkpoint con el servidor de acción de cosmos-framework para reproducir los experimentos de RoboDojo Sim y comparar variantes de entrenamiento.
- Evaluación de world models como base de representación: usar las K/V del modelo de vídeo como entrada del ActionDiT para medir cuánto conocimiento visual transfiere al control.
- Estudio de horarios de ruido desacoplados: servir de referencia para experimentos que comparen difusión acoplada frente a desacoplada en políticas de acción.
- Punto de partida para fine-tuning en nuevos entornos simulados: al ser un checkpoint EMA en bf16, puede reutilizarse como inicialización en pipelines de entrenamiento con LeRobot v3.0.
- Reproducibilidad de resultados: el repositorio incluye `config.yaml` y `SHA256SUMS`, lo que permite reconstruir la configuración exacta de entrenamiento en un servidor.
- Integración en un pipeline de simulación a gran escala: el servidor de políticas de cosmos-framework permite desplegar el modelo como servicio de inferencia para barridos de evaluación en RoboDojo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio de pesos ocupa 31,7 GB en bf16, por lo que la inferencia requiere al menos una GPU con memoria suficiente para los pesos más el VAE Wan2.2 y las activaciones. Una GPU de 40 GB (A100 40GB) o 80 GB (A100/H100) es el escenario realista.
- GPU recomendadas: A100 80GB o H100 para despliegue cómodo; A100 40GB posible según el margen de activaciones; no se documenta compatibilidad con GPUs de consumo.
- GPU de consumo: no cabe con garantías en RTX 4090 (24 GB) sin cuantización adicional, que no está documentada.
- Opciones de despliegue: servidor de acción de cosmos-framework (`--checkpoint-path <repo> --config-file config.yaml`), que reconstruye el modelo desde la configuración y lee `model/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cosmos3_mot_robodojo_dnf (este) | World model + ActionDiT para control | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Cosmos3-Nano (base) | World model de vídeo | no disponible | no disponible | no disponible | Ecosistema Cosmos |
| Políticas sobre LeRobot (p. ej. ACT, Diffusion Policy) | Políticas de imitación | variable (decenas de millones) | variable | habitualmente permisiva | Hugging Face / repos públicos |

La comparación cuantitativa con alternativas no está disponible porque la información proporcionada no incluye parámetros, benchmarks ni licencia de este modelo.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Entrenado exclusivamente en RoboDojo Sim; el rendimiento en entornos reales o en otros simuladores no está validado.
- El repositorio contiene solo los pesos EMA en bf16 como checkpoint DCP de un rango; no incluye estado del optimizador, lo que limita la reanudación exacta del entrenamiento.
- Requiere dependencias externas no incluidas: VAE Wan2.2 y checkpoint de warm-up de vídeo, con rutas marcadas como placeholders en `config.yaml`.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por la comunidad.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática; al ser un modelo de acción, el riesgo principal es de comportamiento físico incorrecto en el robot, no de texto.
- El nombre del checkpoint codifica hiperparámetros (`s30`, `cps`, `vf64`, `dnf`) sin definición pública, lo que dificulta la reproducibilidad sin acceso al código de entrenamiento.
- Fecha de creación del repositorio en 2026: verificar la vigencia de las dependencias (cosmos-framework, Wan2.2) antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/cosmos3_mot_robodojo_dnf_s30_cps_vf64_scratch_b64_60k_hist2_ego_ema
- VAE Wan2.2 (dependencia): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
