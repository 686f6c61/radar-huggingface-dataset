# ahmedihamdy/Ornith-1.5-35B-A3B-OptiQ-4bit-vision-DFLASH2

## Resumen

Ornith-1.5-35B-A3B-OptiQ-4bit-vision-DFLASH2 es una distribucion empaquetada del modelo Ornith 1.5 35B-A3B en cuantizacion OptiQ de 4 bits, publicada por el usuario ahmedihamdy. No es un modelo entrenado desde cero, sino un build comunitario que combina los pesos del modelo base (mlx-community/Ornith-1.5-35B-A3B-OptiQ-4bit) con su modelo borrador de decodificacion especulativa (jzinno/Ornith-1.5-35B-A3B-DFlash2) en un unico repositorio. El objetivo es que un solo comando de descarga proporcione tanto el modelo grande como su drafter, listo para funcionar en Apple Silicon mediante la aplicacion Astronomical.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 34.660.608.768 parametros totales, con 8 de sus 256 expertos activos por token (aproximadamente 3B de parametros activos), lo que le permite una latencia baja en relacion con su tamano. Soporta entrada de texto e imagen, razonamiento previo a la respuesta (modo thinking), tool calling y una ventana de contexto de 262.144 tokens. La arquitectura declarada en los tags es qwen3_5_moe, lo que sugiere una base derivada de la familia Qwen 3.5.

La relevancia de este build radica en tres puntos: empaqueta el drafter junto al modelo para que la decodificacion especulativa funcione sin configuracion manual, preserva los pesos publicados byte a byte (con verificacion SHA-256 registrada en astronomical-build.json) y anade un kernel de atencion especifico para la GPU de la familia M5 que reduce el coste de la decodificacion especulativa en conversaciones largas. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen3_5_moe), multimodal image-text-to-text |
| Parametros totales | 34.660.608.768 (~35B) |
| Parametros activos | ~3B (8 de 256 expertos por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits OptiQ mixed-precision (build publicado); no se listan otras variantes en este repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx), 9 archivos de pesos; repo de 24,6 GB |
| Modelo base | mlx-community/Ornith-1.5-35B-A3B-OptiQ-4bit y jzinno/Ornith-1.5-35B-A3B-DFlash2 |
| Decodificacion especulativa | Si, con drafter DFlash2 y arbol de borradores (draft-tree) |
| Requisitos de disco | ~23 GB |
| Memoria recomendada | ~24 GB de RAM de modelo para velocidad plena |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, fases de RLHF o DPO). Lo que si se especifica es la arquitectura de inferencia: un MoE con 256 expertos y enrutamiento que activa 8 por token, sobre una base etiquetada como qwen3_5_moe. El modelo es multimodal (procesa texto e imagen) y emplea razonamiento previo a la respuesta mediante etiquetas think.

La innovacion tecnica de este build concreto es el sistema de decodificacion especulativa DFlash2. En cada ronda, el drafter propone 3 tokens por delante del actual y construye un arbol: profundiza donde tiene confianza y ramifica en alternativas donde no la tiene. El modelo objetivo verifica las 4 filas del arbol en un solo paso y conserva todos los tokens con los que esta de acuerdo, mas uno propio, de modo que cada ronda produce hasta 4 tokens. Cada token conservado es una eleccion del modelo objetivo, muestreada de sus propias probabilidades a la temperatura de la peticion. Ademas, desde 2.048 tokens de conversacion el arbol usa un kernel de atencion escrito para la GPU M5 que lee la conversacion una vez para las cuatro filas en lugar de una vez por fila: a 64k tokens tarda 15,1 ms frente a 27,9 ms de la ruta general.

## Capacidades

- Generacion de texto y razonamiento con modo thinking previo a la respuesta.
- Comprension de imagenes (pipeline image-text-to-text): descripcion, respuesta a preguntas sobre imagenes.
- Tool calling y function calling, con lanzamiento de agentes de codigo (claude, codex, opencode) a traves de la CLI de Astronomical.
- Razonamiento multi-paso y uso como agente en tareas encadenadas.
- Ventana de contexto de 262.144 tokens para conversaciones y documentos largos.
- Decodificacion especulativa integrada que acelera la generacion sin cambiar el modelo que decide los tokens.
- Exposicion mediante API compatible con OpenAI y Anthropic para integrarse en clientes existentes.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistencia conversacional local y privada: el modelo gestiona dialogos multi-turno de hasta 262.144 tokens sin que los datos salgan del Mac, adecuado para entornos con requisitos de confidencialidad.
- Agente de codigo en local: mediante `astronomical launch claude`, `codex` u `opencode` se puede ejecutar un agente de programacion sobre el modelo con tool calling, sin depender de APIs en la nube.
- Analisis de imagenes y documentos escaneados: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o fotos acompanadas de preguntas en lenguaje natural.
- Procesamiento de conversaciones largas: con 262k tokens de contexto se pueden resumir o consultar transcripciones extensas, expedientes o bases de conocimiento sin trocear en exceso.
- Prototipado de aplicaciones con API compatible OpenAI/Anthropic: cualquier cliente que hable esos protocolos puede apuntar al servidor local de Astronomical, lo que facilita migrar prototipos sin cambiar codigo.
- Evaluacion de decodificacion especulativa: el repositorio incluye el drafter y las mediciones de latencia, por lo que sirve para estudiar el rendimiento de draft-trees en Apple Silicon.
- Uso en estaciones de trabajo con memoria limitada: Astronomical puede mantener parte de los expertos en SSD y leerlos bajo demanda, lo que permite ejecutar el modelo en Macs con menos de 24 GB de RAM a costa de velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente aporta mediciones de latencia del kernel de atencion del arbol de borradores:

| Medicion | Valor |
|---|---|
| Atencion del arbol a 64k tokens (kernel M5) | 15,1 ms |
| Atencion del arbol a 64k tokens (ruta general) | 27,9 ms |
| Tokens por ronda de especulacion | Hasta 4 |
| Tokens propuestos por el drafter por ronda | 3 |

## Requisitos de hardware

- Disco: aproximadamente 23 GB para la descarga completa (repo de 24,6 GB).
- Memoria: alrededor de 24 GB de RAM de modelo para velocidad plena, configurable como "Maximum model RAM" en Astronomical.
- GPU: el build esta optimizado para Apple Silicon; la decodificacion especulativa a plena velocidad requiere una GPU de la familia M5 (los kernels de drafting usan sus unidades matriciales).
- En Macs sin GPU M5 o con limite de memoria inferior, el modelo sigue funcionando pero decodifica un token a la vez, como el build OptiQ simple.
- Con menos memoria aun, Astronomical mantiene parte de los expertos en el SSD y los lee bajo demanda, lo que reduce la velocidad pero permite ejecutar el modelo.
- Despliegue: aplicacion Astronomical (macOS 14 o posterior) y su CLI `astronomical`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia: el unico dato concreto es el de la atencion del arbol (15,1 ms a 64k tokens con kernel M5 frente a 27,9 ms en la ruta general); no se publican cifras de throughput global.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con el build OptiQ simple del mismo modelo, que se menciona en la model card:

| Modelo | Parametros | Contexto | Decodificacion especulativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-OptiQ-4bit-vision-DFLASH2 | ~35B totales, ~3B activos | 262.144 | Si (drafter DFlash2 integrado) | Apache 2.0 | Hugging Face, catalogo de Astronomical |
| Ornith-1.5-35B-A3B-OptiQ-4bit (build simple) | ~35B totales, ~3B activos | 262.144 | No | Apache 2.0 | Hugging Face (mlx-community) |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- Alucinacion: no se publican evaluaciones de fiabilidad ni tasas de alucinacion; como todo modelo generativo, requiere verificacion en produccion.
- Sesgos: no se documentan sesgos conocidos ni procesos de alineacion del modelo original.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un build comunitario conviene verificar la licencia y condiciones de los modelos base y del drafter por separado.
- Reproducibilidad: el autor afirma que los pesos no se recuantizaron ni reentrenaron y registra SHA-256 de cada archivo, pero es un build no oficial; no hay garantia de soporte por parte de los autores originales.
- Diferencias de salida: la model card advierte que la salida voraz (greedy) puede diferir ligeramente de la decodificacion simple porque algunos kernels matriciales redondean de forma distinta al procesar varias filas a la vez.
- Plataforma: el rendimiento optimo esta ligado a Apple Silicon y, para la especulacion a plena velocidad, a la GPU M5; en otro hardware la ventaja desaparece.
- Memoria: por debajo de ~24 GB el modelo recurre al SSD, con la consiguiente penalizacion de latencia.
- Fecha del repositorio: creado el 2026-11-17 y actualizado el 2026-12-02, con 282 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-OptiQ-4bit-vision-DFLASH2
- Modelo base OptiQ 4-bit: https://huggingface.co/mlx-community/Ornith-1.5-35B-A3B-OptiQ-4bit
- Modelo borrador DFlash2: https://huggingface.co/jzinno/Ornith-1.5-35B-A3B-DFlash2
- Modelo original Ornith 1.5 35B-A3B: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Aplicacion Astronomical: https://getastronomical.com/
- Descargas de Astronomical para Mac: https://github.com/aosama/astronomical/releases/latest
- Documentacion de la API local de Astronomical: https://getastronomical.com/local-api.html
