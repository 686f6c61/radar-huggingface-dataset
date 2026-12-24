# larql/gpt2-xl

## Resumen
`larql/gpt2-xl` es un contenedor VINDEX3 del modelo GPT-2 XL (1.500 millones de parámetros) generado por el usuario larql para la herramienta LARQL v0.7.0 o superior. No es un modelo nuevo: empaqueta los pesos originales F32 de `openai-community/gpt2-xl` sin modificar y añade la estructura del modelo como un grafo ejecutable e inspeccionable, pensado para depuración, análisis de mecanismos internos y ejecución en CPU. El problema que resuelve es el de poder cargar un transformer clásico como grafo consultable e intervenible mediante LQL (el lenguaje de consultas de LARQL), algo que los formatos habituales (safetensors, GGUF) no ofrecen de serie.

El modelo base GPT-2 XL es un transformer autoregresivo de 1.500 millones de parámetros con arquitectura densa, ventana de contexto de 1.024 tokens y entrenamiento solo en inglés. Al ser un modelo base, no dispone de plantilla de chat y está diseñado para completar texto, no para instrucciones. Su relevancia aquí es práctica: sirve como banco de pruebas para inspección de activaciones, edición de pesos y trazado computacional en LARQL, con la ventaja de que los pesos están sin cuantizar (F32) y la licencia MIT permite uso comercial sin restricciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (decoder-only), 48 capas, 1.600 dimensiones de embedding |
| Parametros totales | ~1,5 mil millones (1.557.611.200) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F32 (pesos almacenados sin cuantizar); opción experimental f16 en el backend `metal-lowered-f16` de LARQL |
| Idiomas soportados | inglés (según el modelo base; no disponible en la ficha del repositorio) |
| Licencia | MIT |
| Formato de pesos | VINDEX3 (contenedor de LARQL que incluye los pesos F32 y el grafo estructural); derivado de safetensors de GPT-2 XL |

## Arquitectura y entrenamiento
El contenedor VINDEX3 no modifica la arquitectura de GPT-2 XL: reproduce los 48 bloques de atención multi-cabeza y feed-forward con normalización de capa pre-LN del modelo original, codificados además como grafo ejecutable. La model card indica explícitamente que el empaquetado se realizó a partir del commit `openai-community/gpt2-xl@15ea56dee5df4983c59b2538573817e1667135e2`, y que los digests de procedencia se detallan en `PROVENANCE.md`. No hay información sobre reentrenamiento, fine-tuning adicional ni datos nuevos usados en esta publicación.

Como GPT-2 XL es un modelo base entrenado originalmente por OpenAI sobre corpus en inglés con un objetivo de modelado de lenguaje causal y sin RLHF ni DPO, no se han aplicado alineaciones instructivas. En esta versión tampoco se aplica cuantización: los pesos se conservan en F32 para mantener la fidelidad numérica, mientras que la ruta experimental con backend Metal reduce a f16 con un error máximo de log-probabilidad reportado de 3,5·10⁻² sobre 300 tokens.

## Capacidades
- Generación de texto por completado de prefijo, en inglés.
- Captura e intervención sobre activaciones mediante LQL (consultas y ediciones dentro del grafo).
- Inspección estructural de capas, pesos y flujos de activación (útil para interpretabilidad mecánica).
- Ejecución local en CPU mediante `larql run`.
- Ejecución experimental desde `token ids` en Apple Silicon con `larql vindex3 exec --backend metal-lowered-f16`.
- No dispone de plantilla de chat; no debe usarse como asistente conversacional.
- No soporta, en LARQL v0.7.0, la ruta `larql run --metal`: la herramienta rechaza GPT-2 explícitamente con motivo diagnóstico.
- No es un modelo instructivo: no tiene entrenamiento con instrucciones, RLHF ni DPO.

## Casos de uso
- Interpretabilidad mecánica y análisis de circuitos: con los pesos en F32 y el grafo inspeccionable, se pueden trazar qué cabezas de atención contribuyen a una predicción concreta y auditar un transformer clásico sin construir un pipeline ad hoc.
- Investigación educativa sobre modelos base: permite estudiar en un modelo pequeño y bien conocido cómo se comporta un transformer causal sin alineación, con pesos sin cuantizar y controles directos sobre activaciones.
- Desarrollo y depuración de la propia LARQL: el contenedor VINDEX3 utiliza un formato concreto y sirve como caso de prueba reproducible con digests de procedencia verificables.
- Experimentos de edición de pesos (weight editing): al exponer el grafo computacional de forma ejecutable, se pueden aplicar intervenciones sobre capas concretas y medir el efecto sobre las log-probabilidades del modelo.
- Referencia en pipelines de benchmarking internos: GPT-2 XL es un punto de comparación estable para validar que las intervenciones o cuantizaciones de otros modelos no introducen regresiones respecto a un baseline conocido.
- Análisis de seguridad y sesgos de modelos base: estudiar cómo un modelo sin RLHF completa textos con contenido sesgado o tóxico, y documentar qué representaciones internas correlacionan con esas salidas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La única métrica numérica reportada en la model card es el error máximo de log-probabilidad de la ruta experimental `metal-lowered-f16` en Apple Silicon: 3,5·10⁻² sobre 300 tokens. No hay resultados de MMLU, HumanEval, GSM8K ni de generated text perplexity para este contenedor.

## Requisitos de hardware
- Almacenamiento: el repositorio ocupa 6,2 GB, lo que refleja pesos F32 sin cuantizar.
- VRAM estimada para inferencia completa en F32: en torno a 6-7 GB de VRAM o RAM (los ~1,5B parámetros a 4 bytes por parámetro, más KV cache y buffers). La ruta en CPU usa RAM similar.
- GPU: en LARQL v0.7.0 la ruta `larql run --metal` rechaza GPT-2, por lo que el contenedor solo está soportado en CPU o, en Apple Silicon, mediante la ruta experimental `metal-lowered-f16` desde token ids.
- GPU de consumo: cabe conceptualmente en GPU consumer con ≥8 GB (RTX 3060, RTX 4060 Ti, RTX 4090, Apple M1/M2/M3 con ≥16 GB unificada), pero solo a través de las rutas soportadas por LARQL o exportando los pesos a otro formato.
- Despliegue: la ruta oficial es `larql run hf://larql/gpt2-xl "..."` (CLI de LARQL ≥0.7.0). Como los pesos originales subyacentes son de GPT-2 XL estándar, vLLM, llama.cpp o TGI podrían cargar la versión estándar `openai-community/gpt2-xl`, aunque no hay documentación de este contenedor VINDEX3 con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado del repositorio |
|---|---|---|---|---|---|
| larql/gpt2-xl (este) | ~1,5B | 1.024 tokens | MIT | VINDEX3 (pesos F32 + grafo) | 0 descargas, 0 likes; creado y actualizado el 2026-12-24 |
| openai-community/gpt2-xl | ~1,5B | 1.024 tokens | MIT | safetensors | Muy popular, modelo de referencia de GPT-2 XL |
| gpt2-large de openai-community | ~774M | 1.024 tokens | MIT | safetensors | Alternativa más ligera del mismo linaje |
| GPT-Neo 1.3B (EleutherAI) | ~1,3B | 2.048 tokens | MIT | safetensors | Modelo base alternativo de tamaño comparable |
| Pythia 1.4B (EleutherAI) | ~1,4B | 2.048 tokens | Apache 2.0 | safetensors | Alternativa con checkpoints intermedios para interpretabilidad |

El contenedor no añade rendimiento respecto a GPT-2 XL estándar (los pesos son idénticos), pero sí aporta rasgos diferenciales que los otros modelos no ofrecen: pesos sin cuantizar accesibles como grafo ejecutable, soporte de LQL y procedencia verificable con digests.

## Limitaciones y advertencias
- Es un modelo base sin plantilla de chat ni entrenamiento instructivo: responde con completados y no sigue instrucciones de forma fiable.
- Ventana de contexto limitada a 1.024 tokens: no es adecuado para conversaciones o documentos largos.
- Solo apto para inglés; los experimentos en castellano producirán salidas de baja calidad.
- Sesgos conocidos: al venir de GPT-2 XL sin alineación, puede generar contenido sesgado o tóxico; no debe desplegarse en aplicaciones de cara al público sin filtros y controles adicionales.
- Riesgo alto de alucinación en preguntas factuales: es un modelo base para completar texto, no un asistente con conocimiento verificado.
- Depende de LARQL v0.7.0 o superior: no funciona con versiones anteriores.
- La ruta `larql run --metal` no está soportada en v0.7.0; la ruta experimental `metal-lowered-f16` solo acepta token ids en Apple Silicon y cuantiza los pesos a 16 bits (error máximo de log-probabilidad 3,5·10⁻² sobre 300 tokens).
- La licencia MIT permite uso comercial sin restricciones más allá de conservar el aviso de copyright, pero la calidad limitada del modelo base hará que en la práctica su uso comercial sea marginal.
- El repositorio tiene 0 descargas y 0 likes: es una publicación recién creada sin validación comunitaria; conviene revisar `PROVENANCE.md` y verificar los digests antes de reutilizarlo.
- El pipeline no está declarado en el repositorio: automatizaciones basadas en el campo `pipeline_tag` de Hugging Face no lo detectarán.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/larql/gpt2-xl
- Modelo base GPT-2 XL: https://huggingface.co/openai-community/gpt2-xl
- Sitio de VINDEX3: https://vindex3.org
- Repositorio de LARQL: https://github.com/chrishayuk/larql
- Procedencia y digests: https://huggingface.co/larql/gpt2-xl/blob/main/PROVENANCE.md
