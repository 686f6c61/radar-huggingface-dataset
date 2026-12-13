# Misakachain/SmolLM2-1.7B-Instruct-PALW

## Resumen

SmolLM2-1.7B-Instruct-PALW es una conversion del modelo SmolLM2-1.7B-Instruct de Hugging Face TB a un formato propietario de inferencia entera determinista denominado PALW, orientado a la clase Testnet-12 de la red MISAKA. El autor de la conversion es el usuario Misakachain, que no modifica los pesos en el sentido de un reentrenamiento, sino que los empaqueta en artefactos binarios con identificadores de clase y raices de inventario verificables criptograficamente. El modelo base es un transformer decoder-only de 1.700 millones de parametros publicado originalmente por Hugging Face TB bajo licencia Apache 2.0.

La relevancia de esta publicacion es acotada: no se trata de un modelo nuevo ni de un fine-tuning con datos adicionales, sino de un contenedor de inferencia para un runtime concreto. La model card limita explicitamente el contexto a 512 tokens para la clase Testnet-12, muy por debajo de los 8.192 tokens nativos del SmolLM2 original. El repositorio ocupa 3,7 GB y contiene tres ficheros: un artefacto de clase registrada, un indice de contenedor de replay y un segmento de datos.

Para un desarrollador o investigador fuera del ecosistema MISAKA, este repositorio no aporta capacidades nuevas respecto al SmolLM2-1.7B-Instruct original, y su uso requiere el runtime PALW, que no se distribuye en el propio repositorio. La utilidad practica esta ligada a la verificacion de integridad y a la participacion en la red Testnet-12, no a la inferencia convencional con vLLM, llama.cpp o Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct); empaquetada en formato de inferencia entera determinista PALW |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en la clase Testnet-12 segun la model card; el modelo base soporta 8.192 tokens |
| Tipos de cuantizacion | no disponible; el formato PALW es de inferencia entera determinista, sin detalle de precisiones publicadas |
| Idiomas soportados | no disponible en la model card; el modelo base SmolLM2 es predominantemente ingles con soporte limitado de otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | propietario PALW (`.palwtir`, `.palwart`, `.palwseg`); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B-Instruct, un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, entrenado por Hugging Face TB sobre un corpus de varios billones de tokens y posteriormente alineado mediante instrucciones y optimizacion por preferencias. No se ha realizado ningun entrenamiento adicional en esta publicacion: la model card describe una conversion de formato, no un fine-tuning, y no aporta datos sobre tokens de entrenamiento, composicion del dataset ni metodos de alineamiento mas alla de los heredados del modelo base.

La innovacion tecnica declarada es el formato PALW, que convierte los pesos a un esquema de inferencia entera determinista con artefactos verificables mediante SHA-256 y raices de Merkle (inventory root y container root). El objetivo es la reproducibilidad bit a bit de la inferencia en la red Testnet-12, algo que los formatos de coma flotante estandar no garantizan entre plataformas. La model card no detalla el esquema de cuantizacion entera, el numero de bits por peso ni el algoritmo de redondeo empleado.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo base SmolLM2-1.7B-Instruct.
- Razonamiento basico y resolucion de problemas sencillos de matematicas de nivel escolar, limitado por el tamano del modelo.
- Generacion de codigo en lenguajes populares, con calidad propia de un modelo de 1.700 millones de parametros.
- Inferencia determinista y reproducible bit a bit dentro del runtime PALW, con verificacion de integridad mediante `shasum -a 256 -c SHA256SUMS`.
- Capacidades multilingues: no documentadas en esta publicacion; el modelo base esta orientado principalmente al ingles.
- Soporte de tool calling y comportamiento agentico: no documentado en esta publicacion.
- Modo de razonamiento explicito, vision o audio: no disponibles.

## Casos de uso

- Verificacion de integridad de artefactos: descargar los tres ficheros en `palw-runtime/` y ejecutar la comprobacion SHA-256 para validar que los pesos convertidos coinciden con los identificadores de clase publicados.
- Participacion en la red Testnet-12: registrar la clase y el contenedor candidato en el ledger correspondiente para habilitar la admision del modelo y la autorizacion de mineria, segun los tramites que la model card remite al ledger activo.
- Replay determinista de inferencias: usar el contenedor `.palwart` junto con el segmento `.palwseg` para reproducir exactamente las mismas salidas en distintas maquinas, util en auditoria de resultados.
- Investigacion sobre cuantizacion entera: comparar las salidas del formato PALW con las del SmolLM2 original en coma flotante para medir la degradacion introducida por la conversion, dentro de la ventana de 512 tokens.
- Pruebas de conformidad de runtime: validar implementaciones del runtime PALW comprobando que producen las raices de inventario y contenedor declaradas.
- Docencia sobre formatos de empaquetado de modelos: ilustrar como se estructura un contenedor de inferencia con identificadores criptograficos frente a un repositorio convencional de safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, ni del modelo convertido ni de la degradacion respecto al SmolLM2-1.7B-Instruct original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el formato PALW; el runtime no se distribuye en el repositorio y no se documentan requisitos. Para el modelo base en FP16 se requieren aproximadamente 3,4 GB de VRAM, y en cuantizaciones de 4 bits alrededor de 1 GB.
- GPU recomendadas: no disponibles para PALW. Para el modelo base, cualquier GPU con al menos 4 GB de VRAM en FP16 (RTX 3060, RTX 4060, T4) o 8 GB para mayor margen de contexto.
- Compatibilidad con GPU de consumo: probable para el modelo base en cuantizacion de 4 u 8 bits; sin confirmar para el runtime PALW.
- Opciones de despliegue: el formato PALW requiere el runtime homonimo, no incluido en el repositorio. El modelo base puede desplegarse con vLLM, llama.cpp, Ollama o TGI si se obtiene por separado desde Hugging Face TB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-PALW | 1,7 B | 512 (clase Testnet-12) | Apache 2.0 | PALW propietario | Repositorio MISAKA, requiere runtime PALW |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 | Apache 2.0 | safetensors | Hugging Face, ampliamente soportado |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | Apache 2.0 | safetensors, GGUF | Hugging Face, ecosistema amplio |
| Llama-3.2-1B-Instruct | 1,2 B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, con restricciones de licencia |

La comparativa relevante es con el propio SmolLM2-1.7B-Instruct: la version PALW reduce el contexto efectivo de 8.192 a 512 tokens y sustituye el formato estandar por un contenedor propietario, a cambio de determinismo bit a bit y verificabilidad criptografica. Frente a Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct, el modelo base compite en la misma categoria de tamano, pero la version PALW no es directamente comparable en usabilidad por la dependencia del runtime.

## Limitaciones y advertencias

- La model card advierte explicitamente de que la publicacion en Hugging Face no concede permisos de admision de modelo, autorizacion de mineria ni estado de mercado POSITION; esos permisos dependen del ledger activo de la red.
- El contexto efectivo se limita a 512 tokens en la clase Testnet-12, muy inferior a los 8.192 tokens del modelo base, lo que restringe tareas de contexto largo.
- El runtime PALW no se distribuye en el repositorio, por lo que los artefactos no son utilizables sin obtenerlo por otra via.
- El formato propietario impide el uso con las herramientas estandar del ecosistema (Transformers, vLLM, llama.cpp, Ollama).
- Riesgo de alucinacion y sesgos heredados del modelo base SmolLM2-1.7B-Instruct, agravados potencialmente por la cuantizacion entera, cuya degradacion no se ha documentado.
- Idiomas soportados no declarados; el modelo base esta orientado al ingles, con rendimiento limitado en castellano.
- Sin descargas ni likes en el momento de la consulta, y sin pipeline declarado, lo que indica ausencia de validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial del modelo base, pero la model card condiciona el uso en la red MISAKA a la verificacion del ledger; conviene revisar los terminos del proyecto antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Misakachain/SmolLM2-1.7B-Instruct-PALW
- Modelo base SmolLM2-1.7B-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a esta publicacion.
