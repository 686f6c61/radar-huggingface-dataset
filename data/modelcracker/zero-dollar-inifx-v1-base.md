# modelcracker/Zero-Dollar-InifX-V1-Base

## Resumen

Zero-Dollar-InifX-V1-Base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por el usuario modelcracker en Hugging Face, con 211.080.244.768 parametros totales y 46 capas. No es un modelo entrenado desde cero: parte del checkpoint base zai-org/GLM-4.5-Air-Base (Zhipu) y lo expande mediante copias de expertos sin pasos adicionales de gradiente, pasando de 106,85B a 211,08B de parametros. Su proposito principal es servir como control experimental y como pieza de un informe tecnico que cuestiona las afirmaciones de entrenamiento de InfiX-V1-base.

El modelo se distribuye con licencia MIT, en formato safetensors y con codigo personalizado (glm4_moe, compatible con sglang). Soporta ingles y chino, y su repo ocupa 643,1 GB. Es relevante ahora porque documenta de forma reproducible una tecnica de expansion de expertos (duplicar familias de expertos y repartir pesos) y porque acompana un analisis forense de pesos y codigo de otro modelo, con implicaciones para la evaluacion de claims de entrenamiento en la comunidad open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (glm4_moe), 46 capas, 45 capas dispersas |
| Parametros totales | 211.080.244.768 (211,08B) |
| Parametros activos | no disponible (cada capa dispersa invoca 11 o 12 slots enrutados mas un experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (codigo personalizado, sglang) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLM-4.5-Air-Base de Zhipu: 46 capas, de las cuales 45 son dispersas, con atencion local/global segun la posicion de capa (coincide con el esquema de Step-3.5-Flash en las posiciones 0 a 40) y atencion de ventana deslizante con 192 dimensiones por cabeza en queries y keys y 128 en values. Cada experto enrutado consta de tres matrices de dimensiones 4.096 y 1.408, lo que da exactamente 17.301.504 parametros por experto.

La innovacion central es la expansion sin entrenamiento: se conservan las 46 capas del checkpoint base y cada una de las 45 capas dispersas crece de 128 familias de expertos a 260 o 264 slots enrutados, escribiendo 6.020 copias adicionales a disco. El router mantiene las 8 familias con mayor puntuacion y, en disputas ajustadas entre el octavo y el noveno puesto, consulta la separacion de puntuaciones cercanas y las afinidades brutas antes del sesgo, permitiendo que la octava familia ceda hasta una cuarta parte de su peso a las siguientes tres o cuatro. No se realizo ningun paso de gradiente adicional; el modelo resultante es un control experimental, no un modelo preentrenado ni ajustado con instrucciones.

## Capacidades

- Generacion de texto en ingles y chino; es un checkpoint base, sin ajuste de instrucciones declarado.
- Razonamiento y generacion de codigo solo en la medida en que lo herede del checkpoint GLM-4.5-Air-Base; no hay evaluaciones propias publicadas.
- Soporte de tool calling y function calling: no disponible como capacidad verificada; el informe menciona tokens de dialogo, herramientas y razonamiento (separador DSML en el ID 128825), pero no se documenta su funcionamiento.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a en y zh.
- Sin vision ni audio.
- Compatible con sglang mediante codigo personalizado.

## Casos de uso

- Control experimental en investigacion sobre MoE: sirve para comparar el efecto de duplicar familias de expertos y repartir pesos frente al checkpoint original GLM-4.5-Air-Base, sin coste de entrenamiento.
- Auditoria forense de modelos: el informe adjunto y el codigo de enrutamiento permiten reproducir analisis de similitud de codigo, nombres de tensores y normas de embeddings entre implementaciones.
- Estudio de routing y balanceo de carga: el mecanismo de cesion de peso entre el octavo y el noveno experto es un caso concreto para investigar politicas de enrutamiento en MoE.
- Evaluacion de robustez de evaluaciones: el ejemplo de WinoGrande (97 frente a 108 aciertos con continuacion, 114 frente a 85 pidiendo letra A/B) ilustra como el formato de la pregunta altera el resultado y puede usarse para disenar diagnosticos.
- Reproducibilidad de claims de entrenamiento: util como referencia metodologica para equipos que quieran verificar si un checkpoint es realmente preentrenado o ajustado.
- Docencia y divulgacion tecnica: ejemplo tangible de que aumentar parametros no equivale a entrenar, con numeros exactos (106,85B a 211,08B, 6.020 copias).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. El unico dato de evaluacion es un diagnostico WinoGrande de 128 preguntas descrito en el informe del autor:

| Diagnostico WinoGrande (128 preguntas) | InfiX-V1-base | Zero-Dollar-InifX-V1-Base |
|---|---|---|
| Eleccion de continuacion mas probable | 97 aciertos | 108 aciertos |
| Respuesta con letra A o B | 114 aciertos | 85 aciertos |

Ademas, el informe menciona "dos mejores ejecuciones suman 42 aprobados mas en 542 programas cortos" (Tabla 4), sin desglose completo disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 211,08B parametros en safetensors, en precision completa (16 bits) rondaria los 420 GB de pesos, mas cache KV.
- GPU recomendadas: no disponible; por tamano, requiere despliegue multi-GPU de clase servidor (A100 80GB, H100 80GB) o inferencia con cuantizacion agresiva.
- Cabe en GPU consumer: no disponible; el repo de 643,1 GB y los 211B parametros lo descartan en configuracion estandar.
- Opciones de despliegue: sglang con codigo personalizado (glm4_moe); vLLM, llama.cpp, Ollama y TGI no estan documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero-Dollar-InifX-V1-Base | 211,08B (MoE, 46 capas) | no disponible | WinoGrande: 108/128 (continuacion), 85/128 (A/B) | MIT | Hugging Face, safetensors, sglang |
| GLM-4.5-Air-Base (modelo base) | 106,85B (MoE, 46 capas) | no disponible | no disponible | no disponible | Hugging Face (zai-org) |
| InfiX-V1-base | no disponible | no disponible | WinoGrande: 97/128 (continuacion), 114/128 (A/B) | no disponible | Hugging Face (InfiX-ai) |

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste de instrucciones; no debe usarse directamente como asistente conversacional sin post-entrenamiento.
- La expansion de expertos no anade conocimiento: los 6.020 expertos duplicados replican pesos existentes y solo cambian el enrutamiento.
- El informe del autor senala normas de embedding anomalas en InfiX (el separador DSML en el ID 128825 tiene norma 2.009 veces la referencia de baja norma en la entrada y 0,925 veces la mediana en la cabeza de salida), lo que sugiere preguntas abiertas sobre datos formateados en el entrenamiento; estas observaciones no son concluyentes por si solas.
- Riesgo de alucinacion: no evaluado; al ser base y solo en en/zh, el riesgo en otros idiomas es alto.
- Contexto maximo no documentado; no asumir ventanas largas sin verificacion.
- Licencia MIT permite uso comercial, pero el codigo personalizado y la dependencia de sglang deben revisarse antes de produccion.
- El repo ocupa 643,1 GB y el modelo tiene 45 descargas y 0 likes: ecosistema minimo, sin soporte comunitario ni mantenimiento garantizado.
- Los resultados de WinoGrande muestran una inversion de 40 preguntas segun el formato de evaluacion, lo que advierte sobre la fragilidad de las metricas presentadas.

## Enlaces

- Hugging Face: https://huggingface.co/modelcracker/Zero-Dollar-InifX-V1-Base
- Repositorio GitHub: https://github.com/modelcracker/Zero-Dollar-InifX-V1-Base
- Codigo de enrutamiento: https://github.com/modelcracker/Zero-Dollar-InifX-V1-Base/blob/main/runtime/expansion.py
- Calendario de capas: https://github.com/modelcracker/Zero-Dollar-InifX-V1-Base/blob/main/accord.json
- Informe (PDF en ingles): https://huggingface.co/modelcracker/Zero-Dollar-InifX-V1-Base/blob/main/InfiX-V1-Base-Is-Not-a-Pretrained-Model.pdf
- Informe (PDF en chino): https://huggingface.co/modelcracker/Zero-Dollar-InifX-V1-Base/blob/main/InfiX-V1-Base%E6%A0%B9%E6%9C%AC%E4%B8%8D%E6%98%AF%E9%A2%84%E8%AE%AD%E7%BB%83%E6%A8%A1%E5%9E%8B.pdf
- Model card en chino: https://huggingface.co/modelcracker/Zero-Dollar-InifX-V1-Base/blob/main/README.zh-CN.md
- Paper de InfiX: https://arxiv.org/abs/2611.41324
- Modelo InfiX-V1-base: https://huggingface.co/InfiX-ai/InfiX-V1-base
- Modelo base GLM-4.5-Air-Base: https://huggingface.co/zai-org/GLM-4.5-Air-Base
