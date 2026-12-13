# Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-GGUF es una cuantizacion ternaria (formato PTQ1_0) del modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, publicada por Morse-AI. Se distribuye en formato GGUF para su uso con llama.cpp y deriva de la familia Qwen3.5, segun las etiquetas del repositorio. La variante "Uncensored" indica que el modelo ha sido sometido a un proceso de abliteration o fine-tuning orientado a eliminar los rechazos de seguridad del modelo original, lo que lo hace adecuado para tareas de red-teaming y experimentacion, pero no para despliegues de produccion sin salvaguardas externas.

El interes tecnico principal reside en la cuantizacion ternaria: los pesos se representan con valores de muy baja precision (esencialmente tres niveles), lo que reduce drasticamente el espacio de almacenamiento (el repositorio ocupa 6,0 GB) y permite ejecutar un modelo nominal de 27B en hardware de consumo. El modelo declara capacidades de razonamiento, tool calling, function calling y uso agentico, ademas de conversacion multi-turno.

La ficha se basa unicamente en los metadatos disponibles en Hugging Face. No se han publicado en la informacion proporcionada detalles sobre arquitectura interna, composicion del dataset de entrenamiento, resultados de benchmarks ni idiomas soportados, por lo que esos apartados se marcan como no disponibles. El acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun etiquetas); detalles no disponibles |
| Parametros totales | 27B nominales (nombre del modelo); 1.419.264 parametros reportados en safetensors (dato inconsistente, ver advertencias) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria PTQ1_0 (GGUF); otros niveles no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base pertenece, segun las etiquetas, a la familia Qwen3.5, lo que implica una arquitectura transformer decoder-only. La cuantizacion aplicada es ternaria en formato PTQ1_0, un esquema de post-training quantization que reduce los pesos a tres niveles de representacion, con el objetivo de minimizar el uso de memoria y permitir inferencia en CPU o GPU de gama baja mediante llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La variante "Uncensored" sugiere un proceso de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) o un fine-tuning sin datos de alineacion de seguridad. No se detalla la metodologia exacta. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito (etiqueta "reasoning" en los tags del repositorio).
- Tool calling y function calling.
- Uso agentico y razonamiento multi-paso (tag "agentic").
- Orientado a red-teaming y experimentacion sin restricciones de rechazo.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Red-teaming de sistemas de IA: el modelo, al estar abliterated, permite generar respuestas que un modelo alineado rechazaria, lo que resulta util para probar la robustez de filtros y clasificadores de seguridad en pipelines propios.
- Investigacion sobre cuantizacion ternaria: sirve para medir la perdida de calidad de un modelo de 27B nominales comprimido a PTQ1_0 en tareas de razonamiento y codigo, comparando con el modelo base en FP16.
- Despliegue local en hardware de consumo: con 6,0 GB de pesos, cabe en GPUs con 8 GB de VRAM o incluso en inferencia CPU con llama.cpp, lo que permite experimentar con un modelo de gran tamano sin infraestructura dedicada.
- Generacion de codigo en entornos aislados: el soporte de tool calling permite integrarlo en flujos de autocompletado o generacion de parches en un entorno de desarrollo local sin conexion.
- Agentes autonomos experimentales: las capacidades agenticas y de function calling permiten construir prototipos de agentes que ejecutan herramientas locales (shell, ficheros) en sandbox.
- Analisis de conversaciones y datos sensibles: al ejecutarse en local y sin telemetria, es adecuado para procesar texto que no debe salir de la maquina del investigador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,0 GB para los pesos en PTQ1_0, mas overhead de contexto y KV cache; se recomienda un minimo de 8 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el segmento profesional, A100 o H100 solo si se busca throughput alto, no por necesidad de memoria.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF ternario de forma estandar.
- Latencia y throughput: no disponibles; dependen fuertemente del hardware y del backend de cuantizacion ternaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Uncensored-GGUF | 27B nominales | no disponible | GGUF ternario | Apache 2.0 | Variante abliterated, acceso restringido |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B nominales | no disponible | GGUF ternario | no disponible | Modelo base, alineado |
| Qwen3.5 (modelo original de la familia) | variable | no disponible | safetensors | no disponible | Fuente arquitectonica del modelo |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo ha sido abliterated: eliminara rechazos de seguridad, lo que lo hace inadecuado para aplicaciones de cara al publico sin filtros externos.
- Riesgo elevado de alucinacion y de generar contenido danino, sesgado o inexacto; no debe usarse en produccion sin evaluacion previa.
- La cuantizacion ternaria degrada la calidad respecto al modelo en mayor precision; no se han publicado mediciones de esa perdida.
- Existe una inconsistencia en los metadatos: el campo de parametros safetensors reporta 1.419.264, incompatible con un modelo de 27B; conviene verificar el contenido real del repositorio antes de desplegarlo.
- Idiomas soportados no documentados; el rendimiento en castellano es desconocido.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineacion de seguridad traslada toda la responsabilidad legal y etica al desplegador.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
