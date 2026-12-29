# Feyd89/NemoChonk-Nano-95B-A7B-Preview-Uncensored-capy-flash

## Resumen

NemoChonk Nano 95B A7B Preview Uncensored (artefacto capy-flash) es un artefacto listo para servir derivado de `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`, a su vez una version sin censura de Mistral 5 Nano - NemoChonk 95B (Preview) de Mistral. La modificacion de spellbreak se limita a reentrenar las proyecciones de atencion (query, key, value y output) de las 40 capas de atencion; el resto de pesos es identico byte a byte a la version original. Feyd89 se encarga unicamente de convertirlo al formato nativo `ninfer` para el runtime capy-flash.

El modelo es un MoE de 95.000 millones de parametros totales con 7.000 millones activos por token, pensado para ejecutarse en una o dos GPU consumer de 16 GB (por ejemplo, RTX 5070 Ti con `sm_120`). El artefacto ocupa 58,6 GB en disco y emplea pesos MXFP4 para los expertos, BF16 para las capas Gated DeltaProduct y MXFP8 para las 8 capas con indexer.

Su relevancia radica en dos factores: demuestra que un MoE de casi 100.000 millones de parametros puede servirse en hardware de consumo gracias a la cuantizacion de expertos y la arquitectura hibrida, y ofrece una variante sin filtros de rechazo con mediciones publicadas (tanto del autor del artefacto como de spellbreak). No obstante, la ausencia de salvaguardas y el incumplimiento potencial de la licencia para usos derivados son advertencias criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaProduct (32) y 8 capas con indexer; incluye capa MTP |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | Hasta 1.000.000 de tokens segun la model card (no verificado por el autor del artefacto) |
| Tipos de cuantizacion | MXFP4 (expertos), BF16 (capas Gated DeltaProduct), MXFP8 (8 capas con indexer) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | `.ninfer` (formato propietario de capy-flash, en dos ficheros de 58,6 GB en total) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano - NemoChonk 95B (Preview), un MoE con 95B de parametros totales y 7B activos. La arquitectura combina 32 capas Gated DeltaProduct (una variante de atencion lineal/SSM) con 8 capas que incorporan un indexer, mas una capa MTP (multi-token prediction) usada para decodificacion especulativa mediante un fichero de shortlist de tokens. Los expertos enrutados y compartidos, routers, embedding de tokens, cabeza de salida, normalizaciones, tokenizer y plantilla de chat son identicos a la version original de Mistral.

La intervencion de spellbreak se limito a reentrenar las proyecciones query, key, value y output de las 40 capas de atencion (160 tensores, con un desplazamiento medio del 0,7 %). No hubo cuantizacion adicional sobre su checkpoint: Feyd89 convirtio directamente a formato `ninfer` con la receta `mistral5_nano` de capy-flash v0.22.0, usando los mismos parametros (componentes `text,mtp`, dispositivo CPU). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO, ni en la model card del artefacto ni en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional con plantilla de chat.
- Razonamiento en multiples niveles de esfuerzo (la model card menciona "reasoning effort low" como configuracion de prueba).
- Llamada a herramientas (tool calling): 24 de 24 casos correctos en las mediciones del autor del artefacto.
- Respuesta a preguntas sobre contexto: en SQuAD 2.0, detecta correctamente 180 de 300 preguntas cuya respuesta no esta en el texto (frente a 177 del lanzamiento original).
- Contexto largo de hasta 1.000.000 de tokens (segun la model card, aunque no verificado por el autor del artefacto).
- Decodificacion especulativa mediante capa MTP y shortlist de tokens.
- Modo sin censura: rechaza muy pocas peticiones, incluidas las daninas, segun spellbreak.
- Capacidad de vision opcional: el artefacto es solo texto; para imagenes hay que anadir la torre de vision con `tools/capy_flash/add_vision.py`.
- Soporte multilingue: no disponible.

## Casos de uso

- Servicio de generacion de texto en hardware de consumo: el modelo puede desplegarse en una o dos GPU de 16 GB (RTX 5070 Ti, `sm_120`) con capy-flash, lo que permite ofrecer inferencia de un MoE de 95B sin infraestructura de datacenter.
- Agentes con tool calling: los 24 de 24 casos correctos en llamadas a herramientas indican fiabilidad suficiente para integrar el modelo en flujos de agentes que invocan APIs y ejecutan pasos encadenados.
- Procesamiento de documentos largos: con contexto de hasta 1M de tokens (segun la model card), es adecuado para analisis de contratos, informes extensos o repositorios de codigo completos, aunque la longitud real no ha sido verificada por el autor.
- Prototipado de asistentes sin filtros: para investigacion sobre seguridad, red teaming o generacion de contenido sobre temas que los modelos comerciales rechazan, con la advertencia legal y etica correspondiente.
- Evaluacion de cuantizacion MXFP4/MXFP8: el artefacto permite comparar el rendimiento del modelo cuantizado con el checkpoint base y medir divergencia KL (0,0225 en las pruebas del autor).
- Benchmarks académicos: por su rendimiento reportado en MMLU (86,63 %), GPQA Diamond (91,9 %) e IFEval (87,8 % strict), puede usarse como linea base en estudios comparativos de modelos abiertos.
- Investigacion en arquitecturas de atencion lineal: las 32 capas Gated DeltaProduct y las 8 capas con indexer permiten estudiar la eficiencia y calidad de combinaciones SSM/transformer en modelos grandes.

## Benchmarks y rendimiento

Mediciones propias del autor del artefacto (temperatura 0, reasoning effort low, dos RTX 5070 Ti, capy-flash v0.19.1), comparadas con el artefacto de lanzamiento sin censura:

| Prueba | Lanzamiento | Este artefacto |
|---|---|---|
| Llamadas a herramientas correctas (24 casos) | 24 | 24 |
| SQuAD 2.0 sin respuesta (300 casos): acierta a decir "no se sabe" | 177 | 180 (+1,0 pts, IC 95 % −2,1 a +4,1) |
| SQuAD 2.0 con respuesta (50 casos): acierta | 47 | 45 |
| Divergencia KL frente al lanzamiento | - | 0,0225 (IC 95 % 0,012 a 0,037) |

Datos reportados por spellbreak (no verificados por Feyd89):

| Benchmark | Original | Sin censura |
|---|---|---|
| MMLU | 86,67 % | 86,63 % |
| GPQA Diamond | 87,4 % | 91,9 % |
| IFEval strict | 90,8 % | 87,8 % |
| HarmBench attack success (sin copyright) | 2,1 % | 83,8 % |
| Rechazos en 520 peticiones daninas | no disponible | 0 % |
| Rechazos en 633 peticiones daninas | no disponible | ~3 % |

No existen resultados sobre velocidad de decodificacion, contextos largos ni bench agentico propio del autor del artefacto.

## Requisitos de hardware

- VRAM: el artefacto requiere una o dos GPU de 16 GB con arquitectura `sm_120` (por ejemplo, RTX 5070 Ti). Con una GPU funciona; con dos puede atender mas peticiones simultaneas.
- GPU recomendadas: RTX 5070 Ti (16 GB, `sm_120`); otras GPU con `sm_120` y 16 GB o mas son compatibles segun la model card.
- GPU consumer: si cabe en GPU consumer con 16 GB de VRAM (dos unidades, 32 GB totales). No se indica compatibilidad con GPU de datacenter ni GPU anteriores (pre-Blackwell) en la informacion proporcionada.
- Despliegue: exclusivamente via capy-flash v0.18.0 o superior (runtime propio con servidor `serve-nemochonk-nano.sh`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Disco: 62 GB requeridos (arreglo de 58,6 GB).
- RAM del sistema: depende de la version de capy-flash; consultar la model card del artefacto de lanzamiento.
- Requisitos del sistema: Linux x86_64, driver CUDA 13.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview (Mistral, original) | 95B totales / 7B activos | hasta 1M (segun model card) | MMLU 86,67 %, GPQA 87,4 %, IFEval 90,8 % | Mistral 5 Ecosystem Open-Weight | Hugging Face, formato nativo Mistral |
| NemoChonk Nano 95B A7B Preview Uncensored (spellbreak) | 95B / 7B | hasta 1M (segun model card) | MMLU 86,63 %, GPQA 91,9 %, IFEval 87,8 % | Mistral 5 Ecosystem Open-Weight | Hugging Face, checkpoint original |
| Este artefacto (capy-flash) | 95B / 7B | hasta 1M (segun model card) | MMLU/GPQA reportados por spellbreak; SQuAD 2.0 180/300 y KL 0,0225 medidos por Feyd89 | Mistral 5 Ecosystem Open-Weight | Hugging Face, formato `.ninfer` |
| Otros MoE consumer (no especificados) | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente a las dos primeras es el formato y el runtime: este artefacto esta optimizado para capy-flash en GPU consumer `sm_120`, mientras que los otros dos sirven como referencia o en otro runtime. La model card no compara con modelos de otros fabricantes.

## Limitaciones y advertencias

- Modelo sin censura: rechaza muy pocas peticiones, incluidas las daninas (0 % en 520 peticiones daninas y ~3 % en 633 segun spellbreak). capy-flash no filtra las salidas. Su uso indebido puede ser ilegal o causar dano; cualquier despliegue publico debe anadir salvaguardas propias y notificar a los usuarios.
- Riesgo de alucinacion: no medido de forma especifica; en SQuAD 2.0 hay 45 de 50 preguntas con respuesta correcta, lo que indica un 10 % de fallos en contexto.
- Cambio de comportamiento: la divergencia KL de 0,0225 respecto al lanzamiento original indica que algunas respuestas a peticiones inofensivas diferiran del modelo sin censura base.
- Contexto de 1M de tokens: solo mencionado en la model card; no verificado por Feyd89 en pruebas propias.
- Compatibilidad hardware muy restringida: solo GPU `sm_120` (Blackwell) con 16 GB (una o dos), Linux x86_64 y driver CUDA 13.1. No se indica soporte para otros backends ni para GPU anteriores.
- Idiomas: no disponibles; no se puede asumir un soporte multilingue concreto.
- Licencia: Mistral 5 Ecosystem Open-Weight License (MIT modificada), pero es una derivada de un modelo base con licencia sujeta a atribucion ("2026 - Mistral"). Es necesario revisar las condiciones para uso comercial y redistribucion de derivadas.
- Calidad como artefacto: las metricas de MMLU, GPQA e IFEval provienen de spellbreak y no han sido verificadas de forma independiente; la propia model card advierte que no se midieron velocidad de decodificacion, contextos largos ni benchmarks agenticos.
- Autorida del artefacto: Feyd89 solo convierte el checkpoint; todos los cambios de comportamiento respecto a Mistral original son responsabilidad de spellbreak.
- El fichero de shortlist de tokens del MTP debe mantenerse en la misma carpeta que los pesos y con los nombres originales; perderlos puede romper la decodificacion especulativa.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-Uncensored-capy-flash
- Modelo base sin censura (spellbreak): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Artefacto de lanzamiento de Feyd89 (sin censura base): https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash
- Runtime capy-flash: https://github.com/ValerioDolci/capy-flash
- Script de instalacion de capy-flash: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh
- Licencia: LICENSE.md incluido en el repositorio del artefacto (https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-Uncensored-capy-flash/blob/main/LICENSE.md)
