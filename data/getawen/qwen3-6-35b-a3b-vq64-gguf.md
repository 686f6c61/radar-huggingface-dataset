# GetAwen/Qwen3.6-35B-A3B-VQ64-GGUF

## Resumen

Qwen3.6-35B-A3B-VQ64-GGUF es una cuantizacion GGUF derivada del modelo Qwen3.6-35B-A3B, publicada por el usuario GetAwen. Su particularidad no es el modelo base, sino el formato de compresion empleado: los expertos enrutados de la mezcla de expertos (MoE) se almacenan en un formato de cuantizacion vectorial de 64 entradas (VQ64), con las proyecciones gate y up fusionadas y los tensores alineados a 16 KiB para permitir el streaming de expertos desde almacenamiento flash bajo demanda.

El objetivo declarado es la inferencia en dispositivos moviles, concretamente en la aplicacion iOS Awen/Kitty, que usa el modelo para conversacion en el dispositivo. El fichero resultante ocupa 9.292.808.192 bytes (8,65 GiB), lo que lo hace viable en telefonos con suficiente memoria unificada, a costa de requerir un fork propio de llama.cpp: la version estandar de llama.cpp no puede cargar el formato VQ64.

El modelo base cuenta con 34.660.610.688 parametros totales (aproximadamente 34,66 mil millones) en una arquitectura MoE con 3 mil millones de parametros activos, segun el sufijo A3B del identificador. La licencia es Apache-2.0, heredada del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (aprox. 34,66 mil millones) |
| Parametros activos | aprox. 3 mil millones (indicado por el sufijo A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ64 (cuantizacion vectorial de 64 entradas) para expertos enrutados; pesos densos, embeddings y normas en tipos GGUF estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `qwen36_vq64_fused.gguf`, 9.292.808.192 bytes / 8,65 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos: de los aproximadamente 34,66 mil millones de parametros totales, solo unos 3 mil millones se activan por token, lo que reduce el coste computacional de la inferencia. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO) del modelo original.

La innovacion de esta publicacion es puramente de compresion y despliegue. Los expertos enrutados se almacenan en formato VQ64, con las proyecciones gate y up fusionadas y los tensores alineados a 16 KiB, de modo que cada experto ocupa 720 KiB y puede transmitirse desde flash bajo demanda en lugar de residir completo en memoria. Los pesos densos, embeddings y normas se mantienen en tipos GGUF convencionales. El resultado es un fichero de 8,65 GiB que requiere un fork especifico de llama.cpp integrado en la aplicacion Awen/Kitty; llama.cpp estandar no lo carga.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a la conversacion en el dispositivo.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.6-35B-A3B.
- Capacidad de mezcla de expertos con activacion dispersa: solo una fraccion de los parametros se computa por token.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Conversacion en el dispositivo en iOS: la aplicacion Awen/Kitty usa este fichero para mantener dialogos multi-turno sin enviar datos a la nube, gracias al streaming de expertos desde flash que reduce la huella de memoria.
- Asistentes personales offline: al caber en 8,65 GiB y no requerir GPU dedicada, puede desplegarse en telefonos de gama alta con memoria unificada suficiente para tareas de asistencia sin conexion.
- Prototipado de MoE comprimidos: sirve como referencia tecnica para investigar cuantizacion vectorial de expertos y estrategias de streaming de pesos en dispositivos con almacenamiento rapido.
- Aplicaciones de privacidad estricta: el procesamiento local elimina la exposicion de datos a servidores externos, adecuado para entornos con requisitos de confidencialidad.
- Evaluacion de formatos GGUF no estandar: util para equipos que quieran medir el impacto de VQ64 en calidad y latencia frente a cuantizaciones convencionales como Q4_K_M.
- Distribucion de modelos grandes en movilidad: el layout alineado a 16 KiB y el streaming por experto facilitan empaquetar un modelo de 34,66 mil millones de parametros en un paquete de aplicacion movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 8,65 GiB; se necesita memoria suficiente para los pesos cargados y el estado de inferencia, no cuantificado en la informacion disponible.
- GPU recomendadas: no disponible; el diseno esta orientado a CPU y memoria unificada de dispositivos moviles, no a GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible; el formato VQ64 no es cargable por llama.cpp estandar, por lo que las herramientas habituales (Ollama, llama.cpp, vLLM, TGI) no sirven sin el fork especifico.
- Opciones de despliegue: exclusivamente el fork de llama.cpp integrado en la aplicacion Awen/Kitty.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-VQ64-GGUF (este) | 34,66 mil millones | aprox. 3 mil millones | no disponible | Apache-2.0 | GGUF VQ64 (fork) |
| Qwen3.6-35B-A3B (base) | 34,66 mil millones | aprox. 3 mil millones | no disponible | Apache-2.0 | safetensors |
| Otras cuantizaciones GGUF del mismo base | 34,66 mil millones | aprox. 3 mil millones | no disponible | Apache-2.0 | GGUF estandar |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El formato VQ64 exige un fork propietario de llama.cpp; no funciona con llama.cpp estandar ni con herramientas derivadas como Ollama, vLLM o TGI.
- La cuantizacion vectorial de expertos puede degradar la calidad respecto al modelo base en tareas sensibles; no se han publicado evaluaciones que lo cuantifiquen.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue especifico de esta variante.
- La longitud de contexto no esta documentada; no debe asumirse la del modelo base sin verificacion.
- Aunque la licencia es Apache-2.0, se debe mantener la atribucion y la licencia original del modelo Qwen.
- El repositorio tiene 0 likes y 1262 descargas, con actualizacion reciente; se trata de una publicacion de un tercero, no oficial de Qwen.
- Verificar el SHA-256 (`00a1e35d409a1f85c4b302aad531f67c0d81e6d2636e813c80d753d5999c1179`) antes de usar el fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GetAwen/Qwen3.6-35B-A3B-VQ64-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
