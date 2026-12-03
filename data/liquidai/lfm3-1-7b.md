# LiquidAI/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de 1.730 millones de parametros desarrollado por Liquid AI, disenado especificamente para agentes locales y aplicaciones especializadas que se ejecutan en el borde (telefonos, portatiles y dispositivos con recursos limitados). Forma parte de la familia LFM3, que incluye variantes base, de texto, vision, audio, omni y decision, y se apoya en una arquitectura tri-hibrida propia que combina convoluciones cortas con puerta (gated short convolutions), atencion de ventana deslizante y atencion global.

El modelo ha sido post-entrenado para su uso en arneses agenticos como Hermes Agent, Pi y OpenClaw, y ofrece una ventana de contexto de 256K tokens (entrada mas salida) con un vocabulario de 128.000 tokens. A 4 bits ocupa aproximadamente 1 GB de memoria, lo que lo hace viable en practicamente cualquier dispositivo moderno. Soporta 16 idiomas, entre ellos el castellano.

Su relevancia actual reside en la combinacion de contexto muy largo, entrenamiento orientado a agentes y un perfil de memoria extremadamente bajo, lo que permite desplegar capacidades de razonamiento multi-paso y uso de herramientas sin depender de infraestructura en la nube. La licencia es lfm1.0 (marcada como "other" en Hugging Face), por lo que conviene revisar sus terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hibrida: 24 capas (13 convoluciones cortas con puerta, 5 atencion de ventana deslizante, 6 atencion global) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (entrada + salida) |
| Tipos de cuantizacion | no disponible (la model card menciona uso a 4 bits, ~1 GB) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16) |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |
| Vocabulario | 128.000 tokens |
| Tamano del repo | 3,5 GB |
| Modelo base | LiquidAI/LFM3-1.7B-Base |

## Arquitectura y entrenamiento

LFM3-1.7B emplea una arquitectura tri-hibrida de 24 capas que intercala tres tipos de bloque: 13 capas de convolucion corta con puerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta combinacion busca reducir el coste computacional y de memoria de la atencion completa manteniendo la capacidad de modelar dependencias de largo alcance, algo critico para sostener una ventana de 256K tokens en un modelo de solo 1,73B de parametros. El checkpoint publicado es un modelo de texto post-entrenado, no el base.

El post-entrenamiento esta orientado explicitamente a entornos agenticos (Hermes Agent, Pi, OpenClaw), lo que sugiere ajuste supervisado y posiblemente preferencias para mejorar el seguimiento de instrucciones y el uso de herramientas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa. El modelo requiere `trust_remote_code` por el uso de codigo personalizado en transformers.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento multi-paso y ejecucion en arneses agenticos (Hermes Agent, Pi, OpenClaw).
- Soporte de tool calling / function calling orientado a agentes (segun el entrenamiento declarado).
- Capacidades multilingues en 16 idiomas, incluido el castellano.
- Ajuste fino rapido en una sola GPU para especializacion en dominios, formatos y herramientas propios.
- Despliegue en el borde: ~1 GB de memoria a 4 bits, apto para telefonos y portatiles.
- Modelo exclusivamente de texto (la vision, audio y omni corresponden a otras variantes de la familia LFM3).
- No se documenta en la informacion disponible un modo "thinking" explicito ni capacidades de audio o vision en este checkpoint.

## Casos de uso

- Agentes locales en dispositivos: ejecutar un agente autonomo en un portatil o telefono que gestione tareas multi-paso con tool calling, aprovechando el bajo consumo de memoria (~1 GB a 4 bits) y el contexto de 256K tokens.
- Asistentes personales offline: un asistente conversacional que mantenga historiales largos de conversacion sin depender de la nube, gracias a la ventana de contexto extendida.
- Automatizacion de soporte tecnico: gestionar conversaciones multi-turno con documentacion extensa inyectada en el contexto (manuales, tickets previos) sin truncar informacion relevante.
- Procesamiento de documentos largos: resumen, extraccion de entidades y preguntas sobre contratos, informes o transcripciones que superen los 100K tokens en una sola pasada.
- Fine-tuning especializado por dominio: adaptar el modelo en una sola GPU a formatos propios (JSON estructurado, jerga interna, flujos de herramienta concretos) para integrarlo en un producto vertical.
- Generacion de codigo asistida en el editor: integracion en plugins de IDE que requieran baja latencia y ejecucion local, con contexto de repositorio amplio.
- Enrutamiento y clasificacion en pipelines: usar el modelo como clasificador o enrutador de intenciones en sistemas con restricciones de privacidad donde los datos no pueden salir del dispositivo.
- Prototipado rapido de agentes: validar flujos agenticos en local antes de escalar a modelos mayores, gracias a su compatibilidad con arneses estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1 GB a 4 bits (cifra indicada por el autor); en FP16/BF16 los pesos de 1,73B ocupan aproximadamente 3,5 GB, mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060/4060 en adelante) puede ejecutarlo en FP16; a 4 bits cabe en iGPU y telefonos.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales e incluso en dispositivos moviles a 4 bits.
- Opciones de despliegue: transformers (con `trust_remote_code`); no se confirma en la informacion disponible soporte explicito de vLLM, llama.cpp, Ollama o TGI para esta arquitectura tri-hibrida.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B | 1,73B | 256K | lfm1.0 | Arquitectura tri-hibrida, orientado a agentes en el borde |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de solo 1,73B parametros: menor capacidad de razonamiento y conocimiento factual que modelos de mayor tamano; mayor riesgo de alucinacion en tareas de conocimiento especializado.
- Modelo exclusivamente de texto: no procesa imagenes ni audio (esas capacidades estan en otras variantes de la familia).
- La licencia lfm1.0 esta marcada como "other"; es imprescindible revisar los terminos del archivo LICENSE antes de cualquier uso comercial.
- Requiere `trust_remote_code` por el codigo personalizado de la arquitectura, lo que implica ejecutar codigo del autor.
- Aunque declara 16 idiomas, el rendimiento relativo por idioma no esta documentado; el castellano figura entre los soportados pero sin metricas publicas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El soporte de tool calling y agentes depende del arnes y del formato de prompt; conviene validar el comportamiento en produccion.
- El contexto de 256K no implica uso efectivo de toda la ventana; no hay datos publicados sobre degradacion a longitudes extremas.

## Enlaces

- Hugging Face: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Coleccion LFM3: https://huggingface.co/collections/LiquidAI/lfm3
- Blog de lanzamiento: https://www.liquid.ai/blog/lfm3
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola / API: https://console.liquid.ai/dashboard
- Paper (referencia arXiv en tags): arxiv:2612.00514
