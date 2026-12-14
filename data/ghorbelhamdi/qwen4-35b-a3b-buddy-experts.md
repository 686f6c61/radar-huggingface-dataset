# ghorbelhamdi/Qwen4-35B-A3B-buddy-experts

## Resumen

Qwen4-35B-A3B Buddy experts es un repositorio derivado de Qwen4-35B-A3B (modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador) publicado por el usuario ghorbelhamdi. No es un modelo autonomo: contiene unicamente los pesos de los expertos enrutados de las 40 capas del modelo base, convertidos a precision de 2 bits en un formato propietario denominado BME1, pensado para que el motor on-device Buddy (Android) los lea directamente desde la GPU del telefono.

El artefacto se usa en combinacion con el GGUF UD-IQ1_S de Unsloth del mismo modelo base: el GGUF aporta el resto de los tensores (atencion, embeddings, router, etc.) y este repositorio aporta los expertos en un layout optimizado para GPU movil. No hubo entrenamiento ni fine-tuning: los pesos son los originales de Qwen4-35B-A3B degradados a menor precision.

Su relevancia es practica: demuestra una via para ejecutar un MoE de 35B en un telefono Android mediante cuantizacion agresiva (2 bits en expertos, IQ1_S en el resto) y un contenedor especifico para el motor. El repositorio ocupa 10,1 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen4-35B-A3B; 40 capas con expertos enrutados |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base; no se detalla en la model card) |
| Parametros activos | 3.000 millones (segun nomenclatura del modelo base; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en 2 bits (formato BME1); el resto via GGUF UD-IQ1_S de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | BME1 (contenedor propietario del motor Buddy); archivo `experts-q8-2bit.bme` de 10.077.290.496 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 40 capas con expertos enrutados, 35B parametros totales y 3B activos por token. Este repositorio no modifica la arquitectura: extrae los tensores de los expertos enrutados de las 40 capas desde el GGUF Q8_0 de Unsloth y los recodifica en grupos de 2 bits dentro del contenedor BME1, con un layout que la GPU del telefono puede leer directamente sin reordenaciones en tiempo de ejecucion.

No se realizo entrenamiento, fine-tuning ni RLHF/DPO. Los pesos son los del modelo original a menor precision. El motor Buddy combina este archivo con el GGUF UD-IQ1_S del mismo modelo base, que suministra el resto de componentes (atencion, embeddings, router y demas tensores). El SHA-256 del archivo publicado es `90806094f7050db6c351288ac29b1a9f30496e02c2668cdfdf073bc90d61950c`.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la model card).
- Ejecucion on-device en Android sobre la GPU del telefono mediante el motor Buddy.
- Inferencia MoE con activacion dispersa: solo se activan los expertos enrutados por token, lo que reduce el coste computacional frente a un modelo denso de 35B.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistente conversacional offline en Android: el motor Buddy carga el GGUF UD-IQ1_S junto con este archivo de expertos y ejecuta el modelo en la GPU del telefono sin conexion a red, util en escenarios de privacidad o conectividad limitada.
- Prototipado de inferencia MoE en dispositivos moviles: sirve como referencia para ingenieros que quieran evaluar el rendimiento de un MoE de 35B con expertos a 2 bits en hardware movil.
- Investigacion sobre cuantizacion extrema de expertos: el formato BME1 y la combinacion con IQ1_S permiten estudiar el impacto de 2 bits en expertos sobre la calidad frente a cuantizaciones mas conservadoras.
- Aplicaciones de campo sin cobertura: tecnicos o personal en entornos sin red que necesiten un asistente de texto local en un telefono Android.
- Evaluacion de motores on-device: comparar el motor Buddy con otras alternativas (llama.cpp, MLC) usando este mismo modelo base como referencia.
- Demostracion de despliegue hibrido GGUF + contenedor propietario: caso de estudio de como separar expertos y resto de tensores para optimizar el acceso a memoria en GPU movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 10,1 GB para el archivo `experts-q8-2bit.bme`, mas el espacio del GGUF UD-IQ1_S de Unsloth necesario para el resto de tensores.
- VRAM/RAM: no disponible de forma explicita; el diseno apunta a ejecucion en la GPU de un telefono Android, por lo que el consumo debe caber en la memoria grafica compartida del dispositivo.
- GPU recomendadas: GPU integrada de telefono Android compatible con el motor Buddy; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible; el objetivo declarado es on-device movil, no escritorio.
- Opciones de despliegue: motor Buddy (https://github.com/ghorbelhamdi/buddy-android) en Android; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Buddy experts (este) | 35B totales / 3B activos | no disponible | BME1 + GGUF UD-IQ1_S | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors / GGUF | Apache-2.0 | Hugging Face (Qwen) |
| UD-IQ1_S GGUF de Qwen4-35B-A3B (Unsloth) | 35B totales / 3B activos | no disponible | GGUF | Apache-2.0 | Hugging Face (Unsloth) |

La diferencia clave frente al modelo base y al GGUF de Unsloth es el formato: este repositorio no es autonomo y requiere el GGUF para funcionar, pero ofrece los expertos en un layout optimizado para GPU movil. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el GGUF UD-IQ1_S de Unsloth no puede ejecutarse.
- La cuantizacion a 2 bits en expertos y IQ1_S en el resto implica una degradacion de calidad frente al modelo base en precision completa; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Dependencia de un motor propietario (Buddy) y de un formato de contenedor (BME1) sin documentacion publica detallada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni pruebas independientes conocidas.
- No se documentan sesgos, idiomas soportados ni limites de contexto.
- Riesgo de alucinacion heredado del modelo base; no se han publicado analisis especificos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el GGUF de Unsloth deben respetar sus propias condiciones (ambos Apache-2.0 segun la model card).
- Uso en produccion no recomendado sin evaluacion previa: se trata de un artefacto experimental para un motor concreto.

## Enlaces

- Hugging Face: https://huggingface.co/ghorbelhamdi/Qwen4-35B-A3B-buddy-experts
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF UD-IQ1_S de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-IQ1_S
- Motor Buddy para Android: https://github.com/ghorbelhamdi/buddy-android
