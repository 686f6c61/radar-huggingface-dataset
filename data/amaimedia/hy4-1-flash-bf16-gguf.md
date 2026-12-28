# AMAImedia/Hy4.1-flash-BF16-GGUF

## Resumen

Hy4.1-flash es un modelo de lenguaje multimodal de la familia Hunyuan de Tencent, disenado como la variante mas coste-eficiente de la serie Hy. Combina un backbone de 42 capas con arquitectura Mixture-of-Experts (41 capas MoE y 1 densa), 220B parametros totales (incluyendo 63,5B de parametros Engram) y solo 12B parametros activos por token, lo que reduce drasticamente el coste de inferencia frente a modelos densos de tamano comparable.

El modelo acepta entradas de texto e imagen de forma nativa mediante un codificador visual adaptado de SigLIP2-So400m-Patch16-Res512 conectado a traves de un proyector MLP, y soporta una ventana de contexto de hasta 1M tokens. Incorpora ademas un drafter interno de 5 capas (DFly2.1, 0,85B parametros) para decodificacion especulativa de bajo coste constante en contextos largos.

La ficha corresponde al repositorio de cuantizaciones GGUF en BF16 publicado por AMAImedia a partir del modelo base de Tencent y de la cuantizacion de bartowski. Es relevante para desarrolladores que necesitan evaluar un modelo multimodal de contexto muy largo con activacion dispersa y despliegue local o en servidores propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, backbone de 42 capas (1 densa + 41 MoE), atencion hibrida (sparse IndexPool + sliding-window attention en ratio 1:3), LatentMoE, N-gram embedding (Engram), iHC con 4 flujos residuales |
| Parametros totales | 220B (155,5B backbone + 63,5B Engram + 0,43B ViT + 0,85B DFly2.1) |
| Parametros activos | 11,3B texto + 0,43B vision por token (16 de 512 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF (este repositorio en BF16; el modelo base dispone de cuantizaciones adicionales publicadas por bartowski y AngelSlim) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Tencent Hy License (licencia "other") |
| Formato de pesos | safetensors (modelo base) y GGUF (este repositorio) |

## Arquitectura y entrenamiento

El backbone linguistico consta de 42 capas: una capa densa de feed-forward y 41 capas MoE con LatentMoE, donde los expertos enrutados operan en un espacio latente de menor dimension. Cada token activa 16 de 512 expertos enrutados mas un experto compartido. El tamano oculto es 3.072 con un vocabulario de 120.832 tokens y conexiones residuales iHC (identity Hyper-Connections) con 4 flujos residuales.

La atencion es hibrida: atencion dispersa (IndexPool) y sliding-window attention se intercalan en proporcion 1:3. Se anade un mecanismo Engram de N-gram embeddings (bigramas y trigramas aprendidos, recuperados mediante busquedas hash multi-cabeza) que aporta 63,5B parametros adicionales. La vision se procesa mediante un codificador SigLIP2-So400m-Patch16-Res512 de 0,43B parametros conectado por un proyector MLP. Para decodificacion especulativa incorpora DFly2.1, un drafter de 5 capas y 0,85B parametros que reutiliza la cache KV y los indices dispersos del modelo objetivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1M tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Desarrollo frontend y tareas de computer use, segun los apartados destacados de la model card.
- Trabajo de conocimiento cotidiano (everyday knowledge work).
- Conversacion instructiva multi-turno.
- Decodificacion especulativa integrada mediante el drafter DFly2.1.
- Idiomas: ingles y chino.
- No se menciona soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 1M tokens y a la atencion dispersa, que reduce el coste de atender contextos extensos.
- Analisis de documentos extensos: ingesta de manuales, contratos o informes de cientos de miles de tokens en una sola pasada, sin troceado ni recuperacion externa.
- Generacion de codigo frontend: el modelo esta orientado explicitamente a desarrollo frontend, por lo que puede usarse para generar componentes y maquetacion a partir de descripciones e imagenes de referencia.
- Automatizacion de computer use: agentes que interpretan capturas de pantalla y generan acciones sobre interfaces, aprovechando la entrada visual nativa.
- Procesamiento de imagenes con texto asociado: extraccion y resumen de informacion de capturas, graficos o documentos escaneados combinados con instrucciones textuales.
- Despliegue local con cuantizacion GGUF: investigadores y desarrolladores pueden ejecutar el modelo en entornos con memoria limitada usando las cuantizaciones del repositorio, aunque el BF16 completo requiere hardware de gran memoria.
- Traduccion y asistencia bilingue ingles-chino: el modelo soporta ambos idiomas de forma nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio GGUF en BF16 ocupa 576,8 GB, por lo que la inferencia en BF16 completa requiere multiples aceleradores de gran memoria (clase H200 o superior); no cabe en GPU de consumo.
- El modelo activa 11,7B parametros por token, lo que reduce el coste computacional por token frente a un modelo denso de 220B, pero la memoria de pesos sigue dominada por los 220B totales.
- Las cuantizaciones de menor precision del modelo base (publicadas por bartowski y AngelSlim) reducen el requisito de VRAM, aunque no se dispone de cifras concretas de VRAM por cuantizacion en la informacion proporcionada.
- El autor del repositorio indica que las tareas de cuantizacion de modelos de 9B o superiores se realizan en H200 o Blackwell alquilados (aproximadamente 100 USD por cuantizacion).
- Frameworks de despliegue citados en la model card: Transformers, vLLM, SGLang, API compatible con OpenAI y DFly2.1 para decodificacion especulativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Aspecto | Hy4.1-flash | Alternativas |
|---|---|---|
| Parametros totales | 220B (12B activos) | no disponible |
| Contexto | 1M tokens | no disponible |
| Modalidad | Texto e imagen | no disponible |
| Licencia | Tencent Hy License | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados en la informacion disponible.
- La licencia Tencent Hy License impone condiciones especificas de uso comercial que deben revisarse antes de desplegar en produccion.
- El repositorio BF16 de 576,8 GB no es viable en hardware de consumo; es necesario recurrir a cuantizaciones de menor precision o a infraestructura de servidor.
- El repositorio es una cuantizacion de terceros (AMAImedia) sobre el modelo de Tencent y la cuantizacion de bartowski; la calidad de la cuantizacion no esta verificada por el autor original.
- No se documentan sesgos conocidos en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado; el tamano de pesos y la VRAM no deben inferirse a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Hy4.1-flash-BF16-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Cuantizacion de referencia: https://huggingface.co/bartowski/Hy4.1-flash-GGUF
- Cuantizacion alternativa: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Organizacion AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- Telegram: https://t.me/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
