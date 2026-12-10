# bartowski/Egzakta_Kvark-Sparkle-2.0-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un modelo de razonamiento multimodal (texto e imagen) desarrollado por Egzakta AI Lab como un ajuste fino de Qwen4-35B-A3B. Su propuesta central es alcanzar respuestas correctas con trazas de razonamiento mas cortas que las de su modelo base, lo que reduce el coste computacional en inferencia sin sacrificar precision en tareas de razonamiento, matematicas y codigo. Emplea una arquitectura Mixture of Experts (MoE) con decodificacion especulativa mediante Multi-Token Prediction (MTP) y un total de 56.376.690.560 parametros en el checkpoint original.

La version aqui descrita es la cuantizacion GGUF realizada por bartowski con llama.cpp (release b13119), que incluye calibracion imatrix y un rango amplio de precisiones, desde bf16 hasta IQ4_XS. El modelo activa el modo de razonamiento (thinking) por defecto y permite seleccionar entre cuatro niveles de esfuerzo, lo que lo hace interesante para despliegues en produccion donde el coste por token de razonamiento importa.

Es relevante ahora porque combina tres tendencias recientes: modelos MoE de activacion dispersa, razonamiento eficiente con trazas abreviadas y decodificacion especulativa integrada (MTP). Su licencia Apache 2.0 facilita el uso comercial, aunque el soporte de idiomas declarado se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con Multi-Token Prediction (MTP); base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (aprox. 57B en el checkpoint fuente; la nomenclatura comercial indica 35B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, IQ4_XS, Q4_0 (y otras del repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); checkpoint original en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts en el que solo una fraccion de los parametros (aproximadamente 3B) se activa por token, lo que reduce el coste de computo frente a un modelo denso de tamano equivalente. Egzakta AI Lab realizo un ajuste fino orientado a "razonamiento eficiente": el objetivo declarado es que el modelo llegue a la respuesta con trazas de pensamiento mas cortas, manteniendo la calidad. El modo thinking esta activado por defecto y admite cuatro niveles de esfuerzo configurables.

Una innovacion destacable es la integracion de Multi-Token Prediction (MTP) para decodificacion especulativa, que permite predecir varios tokens por paso y acelerar la generacion. Las cuantizaciones de bartowski se generaron con llama.cpp b13119 e incluyen calibracion imatrix para mejorar la fidelidad de los pesos cuantizados. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo thinking activado por defecto.
- Cuatro niveles de esfuerzo de razonamiento configurables para equilibrar latencia y precision.
- Razonamiento matematico avanzado (resultados declarados en AIME 2025 + 2026).
- Generacion de codigo (evaluado con LiveCodeBench v6).
- Capacidades multimodales de entrada: texto e imagen (requiere el fichero mmproj para el componente visual).
- Seguimiento de instrucciones estrictas (evaluado con IFEval).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Razonamiento cientifico y tecnico asistido: el modelo obtiene un 81,25 % en GPQA Diamond (subconjunto de 32 items), por lo que resulta adecuado para responder preguntas de nivel experto en dominios como fisica, quimica o biologia, con el modo thinking activado para maximizar la precision.
- Resolucion de problemas matematicos competitivos: con un 84 % en AIME 2025 + 2026, puede emplearse en tutoria automatizada o generacion de soluciones paso a paso para problemas de alta dificultad.
- Generacion de codigo en pipelines de desarrollo: su pass@1 del 50 % en LiveCodeBench v6 lo hace util para autocompletado, generacion de funciones y revision de codigo, desplegado con llama.cpp u Ollama en servidores con GPU.
- Asistentes conversacionales con control de coste: los cuatro niveles de esfuerzo de razonamiento permiten ajustar la latencia y el consumo de tokens segun la criticidad de cada consulta, usando niveles bajos para consultas triviales y altos para tareas complejas.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text (con el fichero mmproj), puede extraer informacion de capturas, diagramas o formularios y razonar sobre ellos en ingles.
- Cumplimiento estricto de formatos de salida: su 87,5 % en IFEval lo hace apropiado para tareas que exigen respuestas con formato rigido, como extraccion estructurada o generacion de informes con plantillas.
- Despliegue en hardware de gama alta con cuantizacion: la version Q4_K_M (36,13 GB) permite servir el modelo en una sola GPU de 48 GB o en configuraciones multi-GPU consumer, manteniendo calidad razonable.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados), con thinking activado, FP8 y MTP=3:

| Benchmark | Subconjunto | Metrica | Valor |
|---|---|---|---|
| GPQA Diamond | 32 items held-out | Accuracy | 81,25 |
| MMLU-Pro | 32 items held-out | Accuracy | 81,25 |
| IFEval | 32 items held-out | Prompt-level strict accuracy | 87,5 |
| AIME 2025 + 2026 | 25 items held-out | Accuracy | 84,0 |
| LiveCodeBench v6 | 32 items held-out | pass@1 | 50,0 |

Advertencia: los tamanos de subconjunto son muy reducidos (25-32 items), por lo que la incertidumbre estadistica de estas cifras es elevada y no deben compararse directamente con resultados sobre conjuntos completos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para Q4_K_M, 41,5 GB para Q5_K_M, 53-55 GB para Q6_K, 60 GB para Q8_0 y 112,8 GB para bf16.
- GPU recomendadas: A100 80 GB o H100 para precisiones altas (Q8_0, bf16); A100 40 GB, L40S 48 GB o RTX 6000 Ada para Q4_K_M y Q5_K_M.
- GPU consumer: Q4_K_M (36,13 GB) no cabe en una RTX 4090 (24 GB); requiere configuracion multi-GPU (por ejemplo, dos RTX 4090) o una RTX 5090 con 32 GB en cuantizaciones IQ4_XS (32,23 GB) con offload parcial. Las cuantizaciones IQ4_XS e IQ4_NL son las mas viables para entornos con VRAM limitada.
- Opciones de despliegue: llama.cpp (version b13119 o superior), Ollama, y servidores compatibles con GGUF; el repo esta marcado como endpoints_compatible.
- Latencia y throughput: no disponible. La decodificacion especulativa MTP deberia mejorar el throughput respecto a decodificacion estandar, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B (este) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | Razonamiento eficiente, MTP, multimodal |
| Qwen4-35B-A3B (modelo base) | ~35B-A3B | no disponible | no disponible en la informacion | Base del ajuste fino; sin las optimizaciones de razonamiento eficiente |
| Kvark-Sparkle-2.1-35B-A3B | no disponible | no disponible | no disponible | Version posterior indicada en la model card (new_version) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa.

## Limitaciones y advertencias

- Los benchmarks se calcularon sobre subconjuntos held-out de 25-32 items y estan marcados como no verificados; la fiabilidad estadistica es baja.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios cientificos y matematicos con el modo thinking desactivado.
- No se documentan sesgos conocidos ni medidas de mitigacion en la informacion disponible.
- La longitud de contexto no esta especificada, lo que dificulta planificar despliegues con conversaciones largas.
- El repo GGUF ocupa 880,3 GB por la multiplicidad de cuantizaciones; conviene descargar solo el fichero necesario.
- El componente visual requiere el fichero mmproj adicional; sin el, el modelo funciona solo con texto.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de un uso comercial a gran escala.
- Existe una version posterior (Kvark-Sparkle-2.1-35B-A3B) que el autor recomienda como sustituta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Egzakta_Kvark-Sparkle-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Version posterior: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- llama.cpp release b13119: https://github.com/ggml-org/llama.cpp/releases/tag/b13119
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
