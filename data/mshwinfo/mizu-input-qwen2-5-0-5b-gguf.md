# mshwinfo/mizu-input-qwen2.5-0.5b-gguf

## Resumen

mizu-input-qwen2.5-0.5b-gguf es una distribucion cuantizada en formato GGUF del modelo Qwen2.5-0.5B de Alibaba Cloud, publicada por el desarrollador mshwinfo. No se trata de un modelo entrenado desde cero ni de un fine-tuning: la model card indica explicitamente que el archivo es una conversion Q4_0 sin modificar de Qwen/Qwen2.5-0.5B, obtenida del repositorio de mradermacher y verificada por hash SHA-256. Su unico proposito es servir como motor de inferencia local para la funcion de "seleccion de candidatos por IA" de la aplicacion mizu input, un teclado de entrada Zhuyin para HarmonyOS.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 con 494.032.768 parametros totales (aproximadamente 0,5 mil millones) y una ventana de contexto de 32.768 tokens en su version original. La relevancia de esta publicacion no reside en el modelo en si, sino en el patron de despliegue: inferencia completamente en dispositivo mediante llama.cpp, sin enviar pulsaciones del usuario a servidores externos, lo que lo convierte en un ejemplo de integracion de modelos pequenos en aplicaciones moviles con requisitos estrictos de privacidad.

La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial y redistribucion. El repositorio ocupa 9,7 GB, un tamano desproporcionado respecto al archivo GGUF real (352 MB), probablemente por artefactos de versionado del propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-0.5B; no reespecificado en la model card) |
| Tipos de cuantizacion | Q4_0 (unico archivo publicado: `Qwen2.5-0.5B.Q4_0.gguf`) |
| Idiomas soportados | chino (zh); capacidades multilingues del modelo base no declaradas en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (352.154.976 bytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a Qwen2.5-0.5B: un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activaciones SwiGLU y embeddings de tokens compartidos con la cabeza de salida. No hay innovaciones arquitectonicas anadidas por el publicador; el autor declara que el archivo es una conversion sin modificaciones y que conserva el mismo SHA-256 que la version de mradermacher.

No se dispone de informacion sobre el proceso de entrenamiento en la model card proporcionada: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Estos datos pertenecen al modelo base Qwen2.5-0.5B y no se reproducen aqui por no estar incluidos en la informacion disponible. La unica transformacion aplicada es la cuantizacion a Q4_0 para reducir el peso a 352 MB y permitir su ejecucion en telefonos mediante llama.cpp.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 0,5 mil millones de parametros.
- Clasificacion y ranking de candidatos de entrada: uso principal declarado, seleccionar entre candidatos de un metodo de entrada Zhuyin.
- Inferencia totalmente local en dispositivo con llama.cpp, sin conexion de red tras la descarga.
- Soporte de conversacion multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponibles en esta publicacion.
- Capacidades multilingues: la model card solo declara chino; no se confirma el resto de idiomas del modelo base.

## Casos de uso

- Seleccion de candidatos en teclados de entrada: el modelo recibe el contexto de escritura y los candidatos generados por el IME para reordenarlos o puntuarlos; es el caso de uso disenado y el unico documentado por el autor.
- Procesamiento de texto offline en moviles: cualquier aplicacion HarmonyOS que necesite clasificacion o generacion corta sin enviar datos a la nube, gracias a los 352 MB del archivo Q4_0 y la ejecucion con llama.cpp.
- Prototipado de funciones de IA en aplicaciones moviles: el reducido tamano permite integrar un LLM en un APK o descargarlo bajo demanda sin infraestructura de servidor.
- Filtrado y normalizacion de texto de entrada en tiempo real: con 0,5 B de parametros la latencia en CPU movil es compatible con la escritura interactiva.
- Educacion y demostraciones de inferencia en dispositivo: util para ejemplos de privacidad por diseno y despliegue edge.
- Pruebas de integracion de llama.cpp en plataformas moviles: el archivo sirve como referencia verificable por hash para pipelines de CI que validen descargas de modelos.
- Generacion de texto breve en entornos sin conectividad: resumenes de una frase o respuestas cortas donde no se requiere calidad de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 352 MB para los pesos Q4_0, mas overhead de contexto y runtime de llama.cpp (del orden de 100-300 MB adicionales segun longitud de contexto).
- GPU recomendadas: no aplica; el caso de uso es CPU movil. En escritorio puede ejecutarse en cualquier GPU consumer con mas de 1 GB de VRAM.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3050, integradas modernas).
- Opciones de despliegue: llama.cpp (runtime declarado por el autor), y por compatibilidad de formato tambien Ollama, llama-cpp-python y servidores compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; en CPU movil se espera un throughput bajo pero suficiente para ranking de candidatos, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mizu-input-qwen2.5-0.5b-gguf | 494 M | 32.768 (heredado) | GGUF Q4_0 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 | safetensors | Apache 2.0 | Hugging Face, modelo base |
| mradermacher/Qwen2.5-0.5B-GGUF | 494 M | 32.768 | GGUF (multiples cuantizaciones) | Apache 2.0 | Hugging Face, origen del archivo |
| Qwen/Qwen2.5-1.5B | 1.540 M | 32.768 | safetensors | Apache 2.0 | Hugging Face |

Rendimiento comparativo: no disponible; no se han publicado benchmarks para esta distribucion.

## Limitaciones y advertencias

- No es un modelo fine-tuneado: no incorpora entrenamiento especifico para la tarea de seleccion de candidatos del IME; el autor solo redistribuye el modelo base cuantizado.
- Capacidad limitada por el tamano: con 0,5 B de parametros la calidad en razonamiento, codigo y matematicas es muy inferior a modelos de mayor escala; no debe emplearse en tareas que requieran precision alta.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion Q4_0, que introduce perdida de precision adicional.
- Idioma: la model card solo declara chino; el comportamiento en castellano u otros idiomas no esta validado.
- Contexto: aunque el modelo base soporta 32.768 tokens, no se confirma que la configuracion de llama.cpp en la aplicacion movil use esa ventana completa.
- Uso comercial: permitido por Apache 2.0, pero debe conservarse el aviso de copyright de Alibaba Cloud y la atribucion correspondiente.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa del archivo mas alla del hash declarado.
- Tamano del repositorio (9,7 GB) muy superior al del archivo publicado (352 MB), lo que puede indicar artefactos de historial; conviene descargar solo el archivo GGUF concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mshwinfo/mizu-input-qwen2.5-0.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Origen de la cuantizacion: https://huggingface.co/mradermacher/Qwen2.5-0.5B-GGUF
- Pagina de la aplicacion mizu input: https://mshwinfo.github.io/mizu-input-privacy/
- Repositorio con copia de respaldo del archivo (rama `ai-models`): https://github.com/mshwinfo/mizu-input-privacy/tree/ai-models/qwen2.5-0.5b-q4_0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
