# Eeppa/TinyBuddy-500K

## Resumen

TinyBuddy-500K es un modelo de lenguaje extremadamente pequeno (en realidad, los metadatos del Hub indican 743.904 parametros de pesos completos, mientras que la model card declara 547.296, una discrepancia que conviene tener en cuenta) desarrollado por el usuario Eeppa. Se trata de un transformer decoder-only de estilo LLaMA entrenado desde cero sobre un corpus sintetico de historias infantiles al estilo de TinyStories, con una longitud de contexto de 512 tokens y un vocabulario BPE de 2.048 tokens entrenado tambien desde cero.

El modelo no pretende ser un asistente util: su proposito declarado es educativo, como demostracion funcional de hasta donde se puede reducir el tamano de un modelo de lenguaje y seguir obteniendo texto con estructura de frase y cierto aire de cuento. La arquitectura emplea RMSNorm, Grouped Query Attention, MLP con activacion SiLU y pesos atados (tied embeddings), todo en precision float32.

Es relevante ahora por su valor como caso de estudio y como ejemplo minimo reproducible de entrenamiento desde cero (un solo nucleo de CPU, unas 300 iteraciones, perdida final de aproximadamente 0,17). El propio autor advierte en la model card que el modelo esta actualmente roto y que falla tras una o dos frases, por lo que debe tratarse como curiosidad pedagogica y no como componente de produccion. La licencia MIT permite reutilizarlo y modificarlo sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (RMSNorm, Grouped Query Attention, MLP SiLU, embeddings atados) |
| Parametros totales | 547.296 segun la model card; 743.904 segun los metadatos de pesos del Hub (dato discrepante) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; requiere codigo personalizado, `trust_remote_code=True`) |

Detalles adicionales relevantes: 2 capas, 4 cabezas de atencion, 2 cabezas clave-valor (GQA), dimension oculta 96, dimension intermedia del MLP 384, vocabulario de 2.048 tokens y embeddings posicionales absolutos aprendidos.

## Arquitectura y entrenamiento

El modelo sigue el diseno LLaMA clasico pero reducido a una escala minima: dos capas de atencion con Grouped Query Attention (ratio 2:1 entre cabezas de consulta y cabezas clave-valor), normalizacion RMSNorm, activacion SiLU en el MLP y atado de pesos entre la matriz de embeddings y la cabeza de salida. Como embeddings posicionales usa posiciones absolutas aprendidas en lugar de RoPE, lo que lo aleja del LLaMA estandar en ese punto concreto. El tokenizador es un BPE a nivel de byte con 2.048 entradas, entrenado desde cero junto con el modelo.

El entrenamiento se realizo sobre un corpus sintetico de aproximadamente 128.000 tokens con historias infantiles al estilo de TinyStories, usando AdamW durante unas 300 iteraciones en un unico nucleo de CPU, hasta alcanzar una perdida final de aproximadamente 0,17. No se documenta RLHF, DPO, instruccion tuning ni ninguna tecnica de alineacion; tampoco se mencionan innovaciones como decodificacion especulativa o atencion lineal. El resultado oficial es un modelo base entrenado autosupervisadamente sobre texto de cuentos.

## Capacidades

- Generacion de texto autoregresiva muy corta, con estructura de frase sencilla en ingles.
- Generacion de texto con aire de cuento infantil, heredado del dominio de entrenamiento (TinyStories).
- Modelado de patrones basicos del ingles: articulos, nombres propios sencillos, estructuras de frase simples.
- No se documenta razonamiento, conocimiento factual, matematicas ni generacion de codigo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento de varios pasos.
- Multilingue: solo ingles.
- No se documenta vision, audio, modo de razonamiento ("thinking mode") ni otras capacidades especiales.

## Casos de uso

- Docencia sobre entrenamiento de modelos de lenguaje: TinyBuddy-500K permite ejecutar un ciclo completo de inferencia en un portatil modesto para ilustrar tokenizacion, decodificacion autoregresiva y autoatencion sin recursos especiales, algo que modelos mas grandes no permiten en aula.
- Practicas de analisis de arquitectura: al tener solo 2 capas y dimension oculta 96, es facil inspeccionar atenciones, embeddings y similitudes entre tokens en ejercicios de ingenieria.
- Validacion de pipelines de inferencia: sirve como smoke test minimo para comprobar que una instalacion de transformers, un script de generacion o un entorno de CI funciona, gracias a su carga en milisegundos y su tamano de repositorio practicamente nulo.
- Experimentos de entrenamiento reproducible: el autor documenta los datos, el optimizador y el hardware (una CPU), por lo que el ejemplo sirve de plantilla para construir y entrenar un modelo propio de escala minima con fines pedagogicos.
- Investigacion sobre limites de escala: permite comparar curvas de perdida y comportamiento con modelos mas grandes bajo la misma arquitectura, como referencia de la cota inferior de tamano util.
- Generacion de datos sinteticos de prueba: util para rellenar conjuntos de evaluacion con texto de cuentos en ingles muy simple, por ejemplo para probar tokenizadores o metricas de perplejidad en dominios infantiles.
- Empaquetado y despliegue portable: con float32 y menos de un millon de parametros, puede cargarse en dispositivos embebidos o entorno sin GPU, como ejemplo de despliegue minimo con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada en la model card es la perdida final de entrenamiento, aproximadamente 0,17.

## Requisitos de hardware

- Inferencia en CPU: el modelo (menos de 1 millon de parametros, float32) ocupa del orden de unos pocos megabytes, por lo que funciona en cualquier CPU y hasta en un ordenador de placa reducida.
- GPU: no requiere GPU; cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) lo ejecuta sin limitacion alguna de memoria.
- GPU de consumo: cabe en cualquier GPU de consumo, incluso integradas; se recomienda CPU para minimizar la huella.
- Tamano de repositorio: practicamente 0,0 GB segun los metadatos del Hub, lo que confirma su caracter minimo.
- Opciones de despliegue: transformers es el camino documentado (`trust_remote_code=True`); no se publican conversiones a GGUF para llama.cpp ni configuraciones para Ollama, vLLM o TGI, aunque al tratarse de un transformer estandar con codigo personalizado seria necesario exportar previamente en formatos compatibles.
- Latencia y throughput: no se documentan mediciones; la generacion en CPU es inmediata (segundos) dado el tamano y los 512 tokens de contexto maximo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyBuddy-500K | 547.296 (model card) / 743.904 (metadatos) | 512 | TinyStories sintetico (~128K tokens) | MIT | Hugging Face, transformers con `trust_remote_code` |
| TinyStories-1M (por ejemplo, variantes de ELiKaufman / Ronen Eldan) | ~1 millon | 512 | TinyStories | MIT (en la mayoria de variantes) | Hugging Face |
| TinyLlama-1.1B | ~1.100 millones | 2.048 | SlimOrca / corpus web aprox. 3 billones de tokens | Apache 2.0 | Hugging Face, GGUF, Ollama, vLLM |

La comparativa con modelos TinyStories de 1 millon de parametros es la mas directa por origen de datos y escala; el modelo TinyLlama-1.1B sirve como referencia de un "tamano usable" actual y muestra una diferencia de tres ordenes de magnitud en parametros. Los detalles exactos de las variantes TinyStories dependen del repositorio concreto y no pueden confirmarse con la informacion disponible.

## Limitaciones y advertencias

- El propio autor declara que el modelo esta "actualmente roto" y que no es un asistente util.
- Coherencia muy limitada: normalmente se desvia tras una o dos frases.
- Alta repeticion en las generaciones y mala consistencia a largo plazo.
- Sin razonamiento real ni conocimiento factual; solo imita patrones de texto de cuentos infantiles.
- Solo ingles; no hay soporte multilingue.
- Vocabulario de 2.048 tokens, lo que produce tokenizacion poco eficiente y fragmentada para textos generales.
- Requiere `trust_remote_code=True`, con el riesgo inherente de ejecutar codigo personalizado del repositorio, aunque la licencia MIT permita auditarlo.
- Discrepancia entre los parametros declarados en la model card (547.296) y los metadatos de pesos del Hub (743.904); conviene verificar antes de cualquier uso tecnico.
- Sesgos: no se documentan sesgos conocidos, pero el corpus sintetico de cuentos infantiles puede introducir estereotipos propios del genero; no hay evaluacion de seguridad.
- Sin alineacion (no hay RLHF/DPO/instruction tuning), lo que invalida su uso como asistente conversacional.
- Riesgo alto de alucinacion y de generar texto sin sentido en produccion.
- Recomendacion: no apto para uso comercial como componente de producto; util solo como referencia educativa o de pruebas internas, aunque la licencia MIT legalmente permita cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/Eeppa/TinyBuddy-500K
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
