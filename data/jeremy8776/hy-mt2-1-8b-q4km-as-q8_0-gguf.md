# Jeremy8776/Hy-MT2-1.8B-Q4KM-as-Q8_0-GGUF

## Resumen

Hy-MT2-1.8B-Q4KM-as-Q8_0-GGUF es una requantizacion del modelo de traduccion Hy-MT2-1.8B de Tencent, publicada por el usuario Jeremy8776. El modelo original es un transformer especializado en traduccion chino-ingles con 1.791.080.448 parametros. Esta version concreta no anade capacidades nuevas: toma el archivo Q4_K_M publicado por Tencent y lo recuantiza a Q8_0 usando `llama_model_quantize` con la opcion `allow_requantize`, sin modificar los pesos mas alla de ese proceso.

La motivacion del autor es tecnica y muy concreta: el backend Hexagon (NPU de Snapdragon) de llama.cpp dispone de kernels para Q8_0 pero no para los formatos K, de modo que el archivo Q4_K_M original se ejecuta en CPU en esos dispositivos. El Q8_0 oficial de Tencent, presente en el mismo repositorio, contiene pesos distintos que provocaban repeticion de lineas de contexto previas en las pruebas del autor. Esta ficha mantiene los pesos del Q4_K_M pero en un formato cargable por la NPU.

El modelo esta pensado para una aplicacion de interpretacion offline chino-ingles en un Galaxy S24 con Snapdragon 8 Gen 3. La licencia es Apache 2.0, heredada del modelo fuente, y el repositorio ocupa 1,9 GB. Es relevante para desarrolladores que despliegan traduccion en dispositivos moviles con aceleracion NPU mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Hy-MT2-1.8B de Tencent; detalles no disponibles) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (requantizado desde Q4_K_M) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Hy-MT2-1.8B de Tencent. Se sabe que es un modelo de traduccion con 1.791.080.448 parametros y que la unica transformacion aplicada en esta ficha es la requantizacion de Q4_K_M a Q8_0 mediante `llama_model_quantize` con `allow_requantize`, partiendo de la revision `a0c709d9fac510f2c807aa3af52872340dc37a4a` del repositorio `tencent/Hy-MT2-1.8B-GGUF`.

El autor advierte explicitamente de que la requantizacion no anade precision: el archivo no es mas preciso que el Q4_K_M del que procede. El cambio es puramente de formato para permitir la carga en el backend Hexagon de llama.cpp. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Traduccion chino-ingles e ingles-chino, segun la pipeline `translation` declarada en el Hub.
- Generacion de texto conversacional (tag `conversational`).
- Ejecucion en llama.cpp, incluido el backend Hexagon para NPU de Snapdragon con kernels Q8_0.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Interpretacion offline en movil: el caso documentado por el autor es una aplicacion de interpretacion chino-ingles que se ejecuta sin conexion en un Galaxy S24 (Snapdragon 8 Gen 3), aprovechando los kernels Q8_0 del backend Hexagon para descargar trabajo de la CPU a la NPU.
- Traduccion de documentos tecnicos zh-en en local: al ser un GGUF de 1,9 GB, puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp, adecuado para traducir manuales o documentacion por lotes.
- Subtitulado y traduccion de transcripciones: la ventana de contexto no esta documentada, por lo que su uso en textos largos requiere troceado previo y validacion de coherencia entre segmentos.
- Prototipado de pipelines de traduccion: util para evaluar la calidad del modelo base Tencent antes de invertir en infraestructura mayor, dado su reducido tamano y licencia permisiva.
- Integracion en aplicaciones Android con llama.cpp: el formato Q8_0 permite desplegar en dispositivos con NPU Snapdragon donde los formatos K no tienen soporte de kernel.
- Traduccion en entornos con requisitos de privacidad: al ejecutarse completamente en local, los textos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 1.908.528.224 bytes (unos 1,9 GB); la inferencia completa requiere espacio adicional para el contexto KV, no cuantificado en la informacion disponible.
- GPU recomendadas: no disponible. El caso de uso documentado es NPU Hexagon de Snapdragon 8 Gen 3 (Galaxy S24) mediante llama.cpp.
- Cabe en GPU de consumo: si, por tamano, aunque no se documentan pruebas en GPU concretas (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (incluido backend Hexagon), y por el tag `endpoints_compatible`, plataformas de endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT2-1.8B-Q4KM-as-Q8_0 (esta ficha) | 1,79 B | no disponible | zh, en | Apache 2.0 | GGUF Q8_0 |
| tencent/Hy-MT2-1.8B-GGUF (Q4_K_M) | 1,79 B | no disponible | zh, en | Apache 2.0 | GGUF Q4_K_M |
| tencent/Hy-MT2-1.8B-GGUF (Q8_0 oficial) | 1,79 B | no disponible | zh, en | Apache 2.0 | GGUF Q8_0 |

La diferencia practica frente al Q4_K_M es la compatibilidad con los kernels Q8_0 del backend Hexagon. Frente al Q8_0 oficial de Tencent, los pesos de origen son distintos, lo que segun el autor evita la repeticion de lineas de contexto observada con aquel. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- La requantizacion no mejora la precision: la calidad es la del Q4_K_M original, no la de un Q8_0 nativo.
- Solo cubre chino e ingles; no se documenta soporte de otros idiomas.
- No se documenta la longitud de contexto, lo que impide planificar su uso en documentos largos sin pruebas previas.
- Riesgo de alucinacion y de repeticion de contexto inherente al modelo base; el autor reporta repeticiones con el Q8_0 oficial de Tencent, no con este archivo, pero conviene validar en produccion.
- No se documentan sesgos conocidos del modelo base.
- Licencia Apache 2.0, que permite uso comercial; el archivo `LICENSE.txt` de Tencent se incluye sin cambios.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- El SHA-256 del archivo es `d7ff8ca1d1ee337424781c9ca99b7e6c74378caa4527a2783dd4204d3af28f13`; conviene verificarlo tras la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jeremy8776/Hy-MT2-1.8B-Q4KM-as-Q8_0-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF
- Revision del modelo base: `a0c709d9fac510f2c807aa3af52872340dc37a4a`
- llama.cpp: https://github.com/ggml-org/llama.cpp
