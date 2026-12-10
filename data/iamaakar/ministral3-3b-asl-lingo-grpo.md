# iamaakar/ministral3-3b-asl-lingo-grpo

## Resumen

Ministral3-3b-asl-lingo-grpo es un ajuste fino (post-entrenamiento) del modelo Mistralai/Ministral-3-3B-Instruct-2512-BF16, desarrollado por el usuario iamaakar para la competicion White Circle Halo Post-Training (pista ft-mistral). El modelo no es un asistente general, sino un componente especializado dentro de una arquitectura en dos etapas orientada a la traduccion automatica de lenguaje de signos americano (ASL): su funcion concreta es convertir frases y conceptos en ingles en programas linguisticos ASL compactos, expresados mediante dos etiquetas: una de glosas (gloss) y otra de marcadores no manuales (nmm).

El ajuste se realizo con GRPO offline (Group Relative Policy Optimization) sobre Hugging Face Jobs, empleando una GPU H200 durante aproximadamente 4035 segundos, a partir del dataset iamaakar/asl-lingo-grpo-ministral3-3b-v1. El checkpoint resultante se integra con un segundo modelo congelado, ASLFlowPoseGenerator v2, que renderiza las glosas y los marcadores no manuales en movimiento articulado de 123 puntos a 60 FPS en unos 16 ms por clip.

Se trata de un modelo de nicho, con 3.849.090.048 parametros reales (cerca de 3.800 millones), licencia Apache 2.0 y pesos en safetensors. Su relevancia es acotada: sirve como pieza de traduccion semantica dentro de un pipeline de generacion de lenguaje de signos, no como modelo conversacional de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral 3, ajuste fino del modelo Ministral-3-3B-Instruct-2512-BF16) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card solo describe la tarea en ingles hacia ASL) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,7 GB |
| Modelo base | mistralai/Ministral-3-3B-Instruct-2512-BF16 |
| Metodo de post-entrenamiento | GRPO offline (White Circle Halo 1.3.0) |
| Hardware de entrenamiento | 1x H200, 4035,2 s |
| Dataset de ajuste | iamaakar/asl-lingo-grpo-ministral3-3b-v1 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del Ministral-3-3B-Instruct-2512-BF16 de Mistral AI, con aproximadamente 3.800 millones de parametros en precision BF16. Sobre esa base se aplico un post-entrenamiento mediante GRPO offline, una variante de optimizacion por politica relativa a grupos que no requiere un modelo de recompensa en linea durante el entrenamiento, sino que trabaja sobre pares de respuestas pregeneradas. El ajuste se ejecuto con la herramienta White Circle Halo 1.3.0 (comando `halo launch grpo/offline`) sobre una unica GPU H200, con un tiempo total de 4035,2 segundos.

La innovacion tecnica del checkpoint no reside en la arquitectura, sino en el formato de salida que aprende a producir: programas linguisticos ASL estructurados en dos etiquetas, una para glosas y otra para marcadores no manuales. Esa representacion intermedia es la que consume el renderizador ASLFlowPoseGenerator v2 (57M parametros, Rectified-Flow DiT-1D con decodificador WholeBody fsq_v9_clean y 0% de glitches) para generar movimiento articulado de 123 puntos a 60 FPS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron etapas adicionales de RLHF o DPO mas alla del GRPO descrito.

## Capacidades

- Traduccion de frases y conceptos en ingles a programas linguisticos ASL compactos.
- Generacion de glosas ASL dentro de la etiqueta gloss.
- Generacion de marcadores no manuales (expresiones faciales y corporales) dentro de la etiqueta nmm.
- Produccion de una representacion intermedia estructurada que alimenta un renderizador de movimiento de 123 puntos.
- Integracion como primera etapa de un pipeline de dos modelos (traduccion + renderizado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la model card solo documenta la tarea ASL.

## Casos de uso

- Traduccion de texto a lenguaje de signos en tiempo real: el modelo convierte una frase en ingles en glosas y marcadores no manuales que el renderizador ASLFlowPoseGenerator v2 transforma en animacion de 123 puntos a 60 FPS en unos 16 ms por clip, lo que permite generar avatar firmante con latencia baja.
- Generacion de contenido educativo en ASL: a partir de guiones escritos, el modelo produce la secuencia linguistica necesaria para que un avatar firme lecciones, cuentos o material didactico, manteniendo la estructura gramatical propia del ASL.
- Accesibilidad en interfaces conversacionales: integrado en un chatbot o asistente de voz, el modelo traduce las respuestas textuales a programas ASL para que un avatar las represente, ampliando el acceso a personas sordas.
- Investigacion en linguistica computacional del ASL: el formato glosa + nmm permite estudiar la correspondencia entre estructuras del ingles y del ASL, y evaluar la calidad de la traduccion semantica antes del renderizado.
- Prototipado de avatares firmantes para senalizacion digital: el modelo sirve como capa de traduccion en paneles informativos, aeropuertos o servicios publicos que requieran generar mensajes en ASL de forma dinamica.
- Benchmarking de post-entrenamiento con GRPO: al ser un checkpoint de competicion, resulta util como referencia para comparar tecnicas de ajuste fino con GRPO offline en tareas de traduccion estructurada.
- Pipeline de generacion de video ASL por lotes: dado un corpus de frases, el modelo produce los programas linguisticos que despues se renderizan de forma masiva para crear bibliotecas de clips firmados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para comodidad.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: H200 o A100 para entrenamiento y despliegue de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16, y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF), y transformers con safetensors.
- Latencia y throughput: no disponibles para el modelo; la model card solo indica que el renderizador asociado tarda unos 16 ms por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iamaakar/ministral3-3b-asl-lingo-grpo | 3.849.090.048 | No disponible | Traduccion ingles a programas ASL | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | ~3.800 millones | No disponible en esta ficha | Asistente general instruido | No disponible en esta ficha | Hugging Face |
| Modelos especializados en traduccion a lenguaje de signos | No disponible | No disponible | Traduccion texto a glosas o video | Variable | No disponible |

La comparativa directa con otros modelos de traduccion a ASL no esta disponible en la informacion proporcionada. El unico punto de referencia solido es su modelo base, del que hereda arquitectura y tamano, pero del que se diferencia por el post-entrenamiento GRPO y por el formato de salida especifico.

## Limitaciones y advertencias

- Modelo de nicho: no es un asistente general; su utilidad esta limitada a la generacion de programas linguisticos ASL en el pipeline descrito.
- Sesgos conocidos: no disponibles en la model card; al entrenarse sobre un dataset especifico de ASL, puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: no evaluado; en tareas de traduccion estructurada, una glosa incorrecta se propaga directamente al renderizador y produce animaciones erroneas.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni los idiomas soportados; la tarea descrita es de ingles a ASL.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento.
- Dependencia de un segundo modelo: el checkpoint no genera video por si mismo; requiere ASLFlowPoseGenerator v2 para producir movimiento.
- Madurez: creado y actualizado en diciembre de 2026, con 0 descargas y 0 likes, sin validacion externa conocida; no se recomienda su uso en produccion sin evaluacion propia.
- Ausencia de benchmarks: no hay metricas publicadas de calidad de traduccion, lo que impide comparar su rendimiento con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamaakar/ministral3-3b-asl-lingo-grpo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de ajuste: https://huggingface.co/datasets/iamaakar/asl-lingo-grpo-ministral3-3b-v1
- Herramienta White Circle Halo: no disponible
- Paper o blog del modelo: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
