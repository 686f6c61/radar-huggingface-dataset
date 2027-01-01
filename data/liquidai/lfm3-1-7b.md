# LiquidAI/LFM3-1.7B

## Resumen
LFM3-1.7B es un modelo de lenguaje de solo texto de 1,73B parametros desarrollado por LiquidAI, disenado especificamente para agentes locales y aplicaciones especializadas. Forma parte de la familia LFM3 (que incluye variantes base, texto, vision, audio, omni y decision) y se presenta como un modelo orientado al edge, capaz de ejecutarse en telefonos y portatiles con aproximadamente 1 GB de memoria en cuantizacion de 4 bits.

El modelo emplea una arquitectura tri-hibrida propia de LiquidAI con 24 capas que combinan convoluciones cortas con puerta, atencion de ventana deslizante y atencion global, lo que permite mantener una ventana de contexto de 256K tokens con un coste computacional reducido. Ha sido post-entrenado para harnesses agenticos como Hermes Agent, Pi y OpenClaw, y soporta 16 idiomas, incluido el castellano.

Su relevancia actual radica en la combinacion de tamano reducido, contexto largo y entrenamiento especifico para tareas agenticas, lo que lo posiciona como una opcion viable para despliegues en dispositivos con recursos limitados sin renunciar a capacidades conversacionales y de uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hibrida: 24 capas (13 convoluciones cortas con puerta, 5 atencion de ventana deslizante, 6 atencion global) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (entrada + salida) |
| Tipos de cuantizacion | 4 bits mencionado en la model card (aproximadamente 1 GB de memoria) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
LFM3-1.7B se basa en una arquitectura tri-hibrida que combina tres tipos de capas en un total de 24: 13 capas de convolucion corta con puerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Este diseno busca reducir el coste de la atencion tradicional manteniendo la capacidad de modelar dependencias de largo alcance, lo que permite sostener una ventana de 256K tokens con una huella de memoria contenida. El vocabulario es de 128.000 tokens.

El checkpoint publicado es un modelo post-entrenado de solo texto, derivado de LiquidAI/LFM3-1.7B-Base. La model card indica que ha sido post-entrenado para harnesses agenticos como Hermes Agent, Pi y OpenClaw. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles concretos de las fases de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de la propia arquitectura hibrida.

## Capacidades
- Generacion de texto conversacional y multiturno con contexto de hasta 256K tokens.
- Entrenamiento orientado a tareas agenticas y uso de herramientas (harnesses como Hermes Agent, Pi y OpenClaw).
- Soporte multilingue en 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, castellano, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Capacidad de especializacion mediante fine-tuning en una sola GPU para adaptar el modelo a dominios, formatos y herramientas concretos.
- Ejecucion en dispositivos edge gracias a su huella de memoria reducida en cuantizacion de 4 bits.
- Capacidades de razonamiento y codigo: no disponible como dato explicito en la informacion proporcionada.
- Soporte de vision, audio o modo thinking: no disponible (el checkpoint es de solo texto).

## Casos de uso
- Agentes locales en movil: el modelo puede ejecutar tareas agenticas en un telefono con aproximadamente 1 GB de memoria en 4 bits, gestionando conversaciones y llamadas a herramientas sin depender de la nube, gracias a su contexto de 256K tokens.
- Asistentes de escritorio en portatil: integracion en aplicaciones de productividad que requieren mantener historiales largos y contexto de documentos extensos, aprovechando la ventana de 256K tokens y su reducida huella de memoria.
- Automatizacion de flujos con herramientas (harnesses): al estar post-entrenado para Hermes Agent, Pi y OpenClaw, encaja en pipelines agenticos que encadenan llamadas a funciones y razonamiento en varios pasos.
- Atencion al cliente multilingue: con soporte para 16 idiomas, puede atender conversaciones en castellano, ingles, arabe, chino y otros mercados desde un unico despliegue en infraestructura modesta.
- Especializacion por dominio con fine-tuning: equipos que necesiten adaptar el modelo a formatos o herramientas propias pueden hacerlo con fine-tuning en una sola GPU, lo que reduce el coste frente a modelos de mayor tamano.
- Procesamiento de documentos largos en local: resumen, extraccion y preguntas sobre documentos extensos sin salir del dispositivo, dado el contexto de 256K tokens y el bajo requisito de memoria.
- Prototipado rapido de agentes en investigacion: al ser un modelo pequeno con licencia propia y disponibles los pesos en safetensors, resulta adecuado para experimentar con arquitecturas hibridas y evaluar comportamiento agentico en entornos controlados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1 GB en cuantizacion de 4 bits, segun la model card; en precision completa (safetensors, 1,73B parametros) el repo ocupa 3,5 GB.
- GPU recomendadas: no disponible como listado especifico en la informacion; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 4090) puede alojar el modelo en precision completa, y en 4 bits cabe en telefonos y portatiles.
- Cabe en GPU consumer: si, dado que en 4 bits requiere alrededor de 1 GB de memoria.
- Opciones de despliegue: transformers (libreria indicada en los metadatos del Hub); no se confirman en la informacion otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser un modelo entrenado con datos web, es previsible que herede sesgos, pero no hay datos concretos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo de 1,73B, cabe esperar mayor riesgo de alucinacion que en modelos de mayor tamano, aunque no hay cifras en la informacion disponible.
- Limitaciones de contexto o idioma: el contexto maximo es de 256K tokens (entrada + salida); el soporte multilingue cubre 16 idiomas, pero no se detalla la calidad relativa por idioma.
- Restricciones de licencia: la licencia es lfm1.0 (license: other), por lo que conviene revisar el archivo LICENSE del repositorio antes de un uso comercial; no se detallan terminos concretos en la informacion proporcionada.
- Caveats para produccion: el modelo es de solo texto (sin vision ni audio); las opciones de despliegue confirmadas se limitan a transformers; no hay datos publicados de benchmarks ni de latencia/throughput que permitan dimensionar un despliegue productivo.

## Enlaces
- Hugging Face: https://huggingface.co/LiquidAI/LFM3-1.7B
- Blog de lanzamiento LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola/API: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Coleccion LFM3 en Hugging Face: https://huggingface.co/collections/LiquidAI/lfm3
- Paper de referencia (arXiv): 2612.00514
