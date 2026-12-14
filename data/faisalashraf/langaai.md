# faisalashraf/langaai

## Resumen

LangAAI es un modelo de lenguaje de proteinas enmascarado y condicionado por antigeno, disenado especificamente para predecir y disenar secuencias de las regiones determinantes de complementariedad (CDR) de anticuerpos. Lo desarrolla el autor independiente faisalashraf y se publica bajo licencia MIT. A diferencia de la mayoria de modelos de lenguaje de anticuerpos, que procesan unicamente la secuencia del anticuerpo, LangAAI incorpora la secuencia del antigeno diana en una pila de atencion conjunta, de modo que las predicciones sobre el bucle CDR dependen del antigeno que el anticuerpo debe reconocer. El modelo es exclusivamente secuencial: no consume ni produce estructuras tridimensionales.

Tecnicamente se construye sobre el backbone ESM-2 de 35 millones de parametros (`facebook/esm2_t12_35M_UR50D`, anchura 480), que permanece congelado, y anade componentes entrenados: dos torres ESM-2 alimentan una pila de auto-atencion conjunta de 4 capas y 8 cabezas, con adaptadores laterales, embeddings de segmento, un token agrupado (pooled token) y una cabeza LM atada. El checkpoint contiene 48,8 millones de parametros en total, de los cuales 15,5 millones corresponden a las partes entrenadas. La longitud conjunta maxima vista en entrenamiento es de 1.024 tokens, cubriendo anticuerpo y antigeno.

Su relevancia actual reside en el diseno computacional de anticuerpos: al condicionar la generacion de CDR por el antigeno, abre la puerta a tareas de optimizacion de uniones y humanizacion guiada por diana sin necesidad de estructura cristalografica. Es un modelo pequeno (unos 195 MB), desplegable en CPU y orientado a investigacion mas que a produccion de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos torres ESM-2 hacia una pila de auto-atencion conjunta de 4 capas y 8 cabezas |
| Parametros totales | 48,8 M (33,3 M backbone ESM-2 congelado + 15,5 M entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens conjuntos (anticuerpo + antigeno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de proteinas; alfabeto de aminoacidos) |
| Licencia | MIT (pesos y codigo) |
| Formato de pesos | `torch.save` (`langaai.pt`), cargable con `weights_only=True` |

## Arquitectura y entrenamiento

LangAAI parte del backbone ESM-2 `esm2_t12_35M_UR50D` (12 capas, anchura 480), que se mantiene congelado y se almacena integro en el checkpoint para que el fichero sea autocontenido. Sobre el se anaden dos adaptadores laterales (uno por cada lado, cadena pesada y cadena ligera opcional), una pila de auto-atencion conjunta de 4 capas y 8 cabezas que procesa simultaneamente tokens de anticuerpo y de antigeno, embeddings de segmento para distinguir cada modalidad, un token agrupado y una cabeza de lenguaje atada. El state dict final contiene 198 tensores del backbone (33,3 M parametros) y 65 tensores entrenados (15,5 M).

El entrenamiento es de tipo masked language modeling condicionado por antigeno: se enmascaran posiciones de las regiones CDR y el modelo predice los residuos a partir del contexto conjunto anticuerpo-antigeno. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles. Una innovacion destacable es el uso de embeddings rotatorios (rotary embeddings) en el formato introducido por `transformers` 5.0, lo que obliga a usar esa version o superior. El modelo es puramente secuencial y no incorpora informacion estructural.

## Capacidades

- Prediccion de residuos enmascarados en regiones CDR de anticuerpos, condicionada por la secuencia del antigeno diana.
- Codificacion de cadenas pesada y ligera (la ligera es opcional) mediante `encode_antibody`.
- Generacion de embeddings de antigeno mediante `embed_antigen`.
- Diseno de secuencias CDR a partir de un antigeno y un esqueleto de anticuerpo, mediante el comando `design` de la CLI.
- Calculo de puntuaciones de reconstruccion enmascarada (`score_sequence`), que no equivalen a afinidad de union.
- Extraccion de mapas de atencion entre residuos de anticuerpo y antigeno (comando `attention`).
- Interfaz de linea de comandos basada en ficheros JSON de configuracion (`langaai predict|design|embed|attention`).
- Soporte de carga offline y de checkpoint alternativo mediante variables de entorno (`LANGAAI_CHECKPOINT`, `LANGAAI_CHECKPOINT_URL`).
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso; su dominio es exclusivamente proteinas.

## Casos de uso

- Diseno de CDR-H3 guiado por antigeno: dado un antigeno y un esqueleto de anticuerpo, el modelo propone secuencias de CDR-H3 plausibles bajo el contexto de union, util en campanas de descubrimiento de anticuerpos donde no se dispone de estructura.
- Humanizacion de anticuerpos: enmascarando regiones CDR de un anticuerpo murino y condicionando por el antigeno humano, se pueden generar variantes con menor inmunogenicidad preservando el reconocimiento.
- Priorizacion de variantes en bibliotecas: `score_sequence` permite puntuar reconstrucciones de candidatos generados por otras herramientas y filtrar los mas verosimiles antes de sintesis.
- Analisis de especificidad cruzada: comparando las predicciones del modelo sobre un mismo anticuerpo frente a distintos antigenos, se puede explorar que residuos de CDR son sensibles al cambio de diana.
- Investigacion en maduracion de afinidad: el modelo sirve como generador de propuestas en bucles de optimizacion in silico, que luego se validan experimentalmente; para afinidad real hay que entrenar un regresor propio sobre `cls_embedding`.
- Extraccion de representaciones para modelos downstream: los embeddings de anticuerpo y antigeno pueden alimentar clasificadores de union o regresores de propiedades biofisicas.
- Docencia y prototipado en bioinformatica: su tamano reducido (195 MB) y su licencia MIT permiten ejecutarlo en portatiles y modificar el codigo sin restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (48,8 M parametros, ~195 MB de pesos); en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha aceleradores de gama alta por su tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas y en CPU.
- Opciones de despliegue: el paquete propio `langaai` (instalable desde GitHub), con CLI y API Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo autoregresivo estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Condicionado por antigeno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LangAAI | 48,8 M | 1.024 tokens conjuntos | Si | MIT | Hugging Face + GitHub |
| ESM-2 (`esm2_t12_35M_UR50D`) | 35 M | 1.024 tokens | No | MIT | Hugging Face |
| Antiberty / modelos de anticuerpos tipo BERT | no disponible | no disponible | No (solo anticuerpo) | variable | Hugging Face |

La comparativa se limita a ESM-2 como backbone de referencia y a la categoria generica de modelos de lenguaje de anticuerpos; no se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- `score_sequence` no es un predictor de afinidad de union: es una log-verosimilitud de reconstruccion enmascarada. Para afinidad hay que entrenar un regresor propio sobre `cls_embedding`.
- No hay validacion estructural: todo el modelado es secuencial y no ve ni predice estructuras tridimensionales.
- Los intervalos de CDR deben proporcionarse manualmente; no se incluye herramienta de numeracion (por ejemplo, ANARCI), por lo que el modelo no localiza CDR-H3 en una secuencia cruda.
- Antigenos de mas de ~780 residuos empujan la secuencia conjunta por encima de los 1.024 tokens vistos en entrenamiento; el modelo funciona, pero fuera de distribucion.
- Solo secuencias de proteinas: no admite nucleotidos, residuos modificados mas alla de `X` ni complejos multi-antigeno.
- Requiere `transformers>=5.0`; cargarlo con la version 4.x falla por claves ausentes en `rotary_embeddings.inv_freq`.
- Riesgo de alucinacion: como modelo de lenguaje, puede generar secuencias plausibles pero no funcionales; toda propuesta requiere validacion experimental.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre datos de anticuerpos posiblemente sesgados hacia ciertos germlines o familias, las predicciones pueden favorecer esos patrones.
- Licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- Modelo con cero descargas y cero likes en el momento de la consulta: madurez y validacion por la comunidad no acreditadas.

## Enlaces

- Hugging Face: https://huggingface.co/faisalashraf/langaai
- Repositorio GitHub: https://github.com/fbabd/LangAAI
- Documentacion de la CLI: https://github.com/fbabd/langaai/blob/main/docs/cli.md
- Modelo base ESM-2: https://huggingface.co/facebook/esm2_t12_35M_UR50D
