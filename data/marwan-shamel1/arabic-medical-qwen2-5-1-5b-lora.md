# marwan-shamel1/arabic-medical-qwen2.5-1.5b-lora

## Resumen

`marwan-shamel1/arabic-medical-qwen2.5-1.5b-lora` es un adaptador LoRA (PEFT) publicado por el usuario marwan-shamel1 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Por el identificador del repositorio se infiere que el adaptador se ha entrenado para ajustar el modelo base al dominio medico en arabe, aunque la model card no documenta ni el dominio, ni el dataset, ni el procedimiento de entrenamiento.

El repositorio ocupa 0,2 GB y contiene pesos en formato safetensors compatibles con la libreria `peft` y `transformers`, con pipeline de `text-generation` y etiqueta de tarea conversacional. El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parametros con una ventana de contexto de 32.768 tokens y licencia Apache 2.0 (datos del modelo base, no del adaptador).

La relevancia de esta ficha es limitada: el adaptador no presenta descargas ni likes, la model card mantiene la plantilla generica sin rellenar y no se declara licencia ni idiomas soportados. Se trata, por tanto, de un experimento publico sin validacion documentada; cualquier uso en produccion exigiria evaluacion propia y verificacion de la licencia aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA acoplado |
| Parametros totales | 1.500 millones en el modelo base; tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; no se documenta si el adaptador la modifica |
| Tipos de cuantizacion | No disponible en el repositorio del adaptador (el modelo base admite cuantizacion a 8 y 4 bits en GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible; el identificador sugiere arabe para el ajuste |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.21.2, transformers |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal, normalizacion RMSNorm y embeddings de rotacion posicional (RoPE) en el modelo base. El adaptador se distribuye como pesos PEFT en safetensors y se carga mediante `PeftModel` de la libreria `peft` sobre el checkpoint base, sin necesidad de fusionar los pesos.

No hay informacion publicada sobre el entrenamiento del adaptador: ni numero de tokens, ni composicion del dataset, ni hiperparametros (rango LoRA, alpha, tasa de aprendizaje, epocas), ni si se aplico RLHF, DPO o un simple ajuste supervisado. La model card conserva los marcadores "[More Information Needed]" en todas las secciones, incluida la de hiperparametros. El unico dato tecnico explicito es la version de PEFT utilizada (0.21.2) y la referencia bibliografica a Lacoste et al. (2019) para el calculo de emisiones, que aparece en la plantilla sin datos rellenados.

## Capacidades

- Generacion de texto conversacional en el dominio del modelo base, con el ajuste de dominio pretendido por el autor.
- Razonamiento y matematicas basicas heredadas de Qwen2.5-1.5B-Instruct (no verificadas sobre el adaptador).
- Generacion de codigo heredada del modelo base.
- Soporte de tool calling y function calling del modelo base Qwen2.5-Instruct, no confirmado tras el ajuste LoRA.
- Capacidades multilingues del modelo base (Qwen2.5 cubre mas de 29 idiomas), con especializacion presumible en arabe segun el identificador.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistente de consulta medica en arabe: el adaptador se cargaria sobre Qwen2.5-1.5B-Instruct para responder preguntas frecuentes de pacientes en arabe; es adecuado por el ajuste de dominio declarado en el nombre, pero requiere evaluacion clinica previa.
- Clasificacion y extraccion de entidades en informes medicos en arabe: con 32.768 tokens de contexto en el modelo base, puede procesar historiales largos y extraer sintomas, medicacion y diagnosticos en un pipeline de preprocesado.
- Generacion de resumenes de notas clinicas: el modelo puede condensar notas de consulta en arabe; su tamano de 1,5B permite despliegue en una sola GPU consumer.
- Chatbot de triaje inicial: conversaciones multi-turno para orientar al paciente hacia el servicio adecuado, con el modelo base aportando el seguimiento conversacional.
- Traduccion asistida de terminologia medica arabe-ingles: aprovechando el multilingue del modelo base y el ajuste al dominio medico.
- Prototipado de investigacion sobre ajuste LoRA en dominios de baja disponibilidad de datos: el repositorio sirve como ejemplo reproducible de adaptador PEFT sobre un modelo de 1,5B.
- Educacion y formacion sanitaria: generacion de explicaciones divulgativas en arabe sobre patologias comunes, siempre con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion rellenada ni metricas sobre el dominio medico.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 3 GB en fp16 para el modelo base (1,5B parametros); el adaptador LoRA anade un consumo marginal (el repositorio pesa 0,2 GB).
- En cuantizacion 4 bits (GGUF Q4_K_M o AWQ) el modelo base puede ejecutarse con alrededor de 1,5 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en servidor, A100 o H100 quedan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, incluida la gama de entrada con 6-8 GB.
- Opciones de despliegue: `transformers` con `peft` para cargar el adaptador; para servirlo como modelo fusionado, `vLLM`, `TGI` u `Ollama` tras fusionar los pesos LoRA con el base. `llama.cpp` requiere conversion previa a GGUF del modelo fusionado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arabic-medical-qwen2.5-1.5b-lora | 1,5B (base) + LoRA | 32.768 (base) | No disponible | Hugging Face, 0 descargas | Adaptador sin documentar |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Adaptadores medicos en arabe sobre modelos 1-3B | 1-3B | Variable | Variable | Hugging Face | No se dispone de datos concretos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion.
- Licencia no declarada: no puede asumirse uso comercial permitido; habria que contactar con el autor o verificar la licencia del modelo base (Apache 2.0) y la del adaptador por separado.
- Riesgo de alucinacion elevado en dominio medico: un adaptador LoRA sin evaluacion clinica puede generar informacion medica incorrecta; no debe usarse en decisiones sanitarias sin supervision profesional.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no es posible evaluar sesgos de genero, dialecto arabe o sesgo geografico.
- Idiomas soportados no declarados: el ajuste podria degradar el rendimiento del modelo base en idiomas distintos del arabe.
- Sin descargas ni validacion comunitaria: no hay evidencia de que el adaptador haya sido probado por terceros.
- El repositorio solo contiene el adaptador; es obligatorio descargar el modelo base Qwen2.5-1.5B-Instruct para su uso.
- No se documenta compatibilidad con tool calling ni con modos de razonamiento tras el ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/marwan-shamel1/arabic-medical-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia sobre LoRA citado en los tags: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact#compute
