# AtomicChat/CCORE-Web-Coder-4B-GGUF

## Resumen

CCORE Web Coder 4B es un modelo de lenguaje especializado en generacion de diseno web, desarrollado por ccore y cuantizado a GGUF por AtomicChat. Su tarea principal es transformar un brief de diseno en un unico archivo HTML autocontenido para sitios web, presentaciones o infografias. El modelo parte de Qwen3.5-4B-Base y fue afinado especificamente para tareas de desarrollo web, con soporte para React y Babel via CDN.

Esta publicacion es la version cuantizada del modelo original en F16, distribuida en 16 variantes GGUF con precision mixta (Atomic Dynamic) para inferencia local con llama.cpp. El tamano total de parametros es de aproximadamente 4.200 millones, con una ventana de contexto de 32.768 tokens segun el ejemplo de ejecucion de la model card. La variante AD-Q4_K_M ocupa 2,76 GB en disco y mantiene un 90,93% de concordancia top-1 con el modelo F16, lo que la hace viable en GPUs de consumo.

La relevancia de esta ficha radica en que documenta una de las pocas alternativas abiertas y ligeras para generacion de interfaces web completas en local, con licencia Apache 2.0 y un conjunto detallado de metricas de cuantizacion (KLD, perplejidad, concordancia top-1) que permiten elegir la variante adecuada segun el presupuesto de memoria y la fidelidad requerida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-Base) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de ejecucion; no confirmado en model card) |
| Tipos de cuantizacion | Q8_0, AD-Q6_K, AD-Q6_K-Q5_K, AD-Q5_K_M, AD-Q5_K_M-Q4_K_M, AD-Q4_K_M, AD-IQ4_XS, AD-IQ4_XS-IQ3_S, AD-IQ3_S, AD-IQ3_S-IQ3_XXS, AD-IQ3_XXS, AD-IQ2_S, AD-IQ2_S-IQ2_XS, AD-IQ2_XS, AD-IQ2_XXS, AD-IQ1_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (16 variantes) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B-Base, un transformer de 4.200 millones de parametros, afinado por ccore para generacion de diseno web. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La especializacion se orienta a producir un unico documento HTML completo a partir de un brief, con capacidad de incluir React y Babel mediante CDN.

La innovacion tecnica de esta publicacion no esta en el modelo en si, sino en el proceso de cuantizacion. AtomicChat emplea "Atomic Dynamic" (AD), una estrategia de precision mixta entre tensores que asigna bits de forma diferenciada segun la sensibilidad de cada tensor. Los 16 archivos pasaron una comprobacion de tipos contra un diseno planificado de 426 tensores. La matriz de importancia se construyo con 256 fragmentos de 512 tokens de WikiText-2 raw train, y la evaluacion se realizo con ocho fragmentos de 512 tokens del split de test en una NVIDIA RTX A6000, con una perplejidad de referencia F16 de 24,6221.

## Capacidades

- Generacion de documentos HTML completos y autocontenidos a partir de un brief de diseno.
- Creacion de sitios web, presentaciones (slide decks) e infografias en un unico archivo.
- Soporte de React y Babel mediante scripts CDN (requiere acceso a internet en el navegador).
- Modo de razonamiento (thinking) habilitado por defecto; el autor recomienda dejarlo activo.
- Generacion de codigo JavaScript embebido en el HTML (por ejemplo, logica de botones y dialogos del navegador).
- Capacidad multimodal declarada por el autor: la model card menciona entrada de imagen mediante un proyector de vision F16 upstream (mmproj-Qwen3.5-4B-Base-F16.gguf), no incluido en este repo.
- Soporte de plantilla de chat embebida en el GGUF.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Prototipado rapido de landing pages: dado un brief textual, el modelo genera un unico index.html con estructura, estilos y scripts; adecuado para validar conceptos de diseno antes de invertir en desarrollo frontend completo.
- Generacion de presentaciones e infografias: el modelo produce documentos HTML con maquetacion de diapositivas o bloques visuales, utiles para equipos que necesitan material visual sin herramientas de diseno.
- Maquetacion de paginas de eventos o formularios: el ejemplo oficial (pagina de una feria del libro de barrio) muestra la generacion de paginas responsivas con botones funcionales, como un boton "Save" conectado al dialogo de impresion del navegador.
- Educacion y demostraciones de desarrollo web: sirve para mostrar a estudiantes como se compone un documento HTML con React y Babel desde cero, con codigo legible y ejecutable en el navegador.
- Generacion de componentes interactivos aislados: el modelo puede producir fragmentos HTML con JavaScript embebido para prototipos de UI, aprovechando su entrenamiento en React.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse con llama.cpp en hardware propio, permite generar disenos sin enviar briefs a servicios en la nube, adecuado para equipos con datos sensibles.
- Iteracion sobre disenos existentes: con 32.768 tokens de contexto, el modelo puede recibir un HTML previo y un brief de modificacion para regenerar el documento con cambios, aunque la calidad en esta tarea no esta evaluada en la model card.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, ofrece metricas de fidelidad de cuantizacion frente al modelo F16, medidas sobre WikiText-2 (ocho fragmentos de 512 tokens, RTX A6000, perplejidad F16 de referencia 24,6221):

| GGUF | Disco (GB) | KLD medio | KLD p99 | Concordancia top-1 (%) | PPL / F16 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,482 | 0,001419 | 0,009595 | 97,892 | 1,009032 |
| AD-Q6_K | 3,908 | 0,002825 | 0,019254 | 96,618 | 1,009252 |
| AD-Q6_K-Q5_K | 3,694 | 0,005940 | 0,034899 | 96,520 | 1,008901 |
| AD-Q5_K_M | 3,198 | 0,009515 | 0,063166 | 95,098 | 1,011284 |
| AD-Q5_K_M-Q4_K_M | 2,959 | 0,021711 | 0,118025 | 92,353 | 1,022309 |
| AD-Q4_K_M | 2,758 | 0,032291 | 0,211101 | 90,931 | 1,017797 |
| AD-IQ4_XS | 2,672 | 0,035948 | 0,223976 | 90,294 | 1,015274 |
| AD-IQ4_XS-IQ3_S | 2,323 | 0,096339 | 0,711955 | 85,343 | 1,081340 |
| AD-IQ3_S | 2,242 | 0,111574 | 0,647115 | 83,824 | 1,084933 |
| AD-IQ3_S-IQ3_XXS | 2,100 | 0,170223 | 1,189908 | 81,324 | 1,096263 |
| AD-IQ3_XXS | 1,970 | 0,225420 | 1,437425 | 78,235 | 1,086683 |
| AD-IQ2_S | 1,837 | 0,345203 | 1,855124 | 73,333 | 1,159487 |
| AD-IQ2_S-IQ2_XS | 1,649 | 0,463588 | 2,320591 | 68,873 | 1,230625 |
| AD-IQ2_XS | 1,593 | 0,519352 | 2,741723 | 68,333 | 1,228499 |
| AD-IQ2_XXS | 1,450 | 0,730560 | 3,589515 | 61,667 | 1,396788 |
| AD-IQ1_M | 1,387 | 0,995634 | 4,642663 | 57,451 | 1,652668 |

El autor advierte que estas metricas cubren una muestra pequena de prosa y que la calidad de diseno web requiere una evaluacion separada. En la prueba de generacion con prompt corto y decodificacion greedy, AD-Q4_K_M etiqueto correctamente el boton "Save" y lo conecto al dialogo de impresion, mientras que Q8_0 genero un documento completo y continuo emitiendo marcado hasta el limite de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en AD-IQ1_M hasta 4,5 GB en Q8_0, mas la memoria del contexto (a 32.768 tokens el consumo adicional puede ser de varios GB segun backend).
- GPU recomendadas: NVIDIA RTX A6000 (usada para las mediciones), A100 y H100 para mayor throughput; RTX 4090, 3090, 4080 y 4070 Ti para uso en consumer.
- Cabe en GPUs de consumo: si, practicamente cualquier GPU con 6-8 GB de VRAM puede ejecutar las variantes Q4_K_M o superiores; las variantes IQ2/IQ1 caben en GPUs de 2-4 GB.
- Opciones de despliegue: llama.cpp (llama-completion segun el ejemplo oficial), Ollama, y cualquier runtime compatible con GGUF; la model card menciona "endpoints_compatible" como tag.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo recomienda permitir alrededor de 20.000 tokens de salida para un diseno completo, lo que sugiere generaciones largas.
- Para entrada de imagen se requiere un runtime multimodal compatible y el proyector de vision F16 upstream, no incluido en este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AtomicChat/CCORE-Web-Coder-4B-GGUF | 4,2 B | 32.768 (segun ejemplo) | Apache 2.0 | GGUF (16 variantes) | Especializado en diseno web, solo ingles |
| Qwen3.5-4B-Base | 4,2 B (aprox.) | no disponible | no disponible | safetensors | Modelo base generalista del que deriva |
| Alternativas de codigo ligeras (por ejemplo, variantes Qwen-Coder de 3-7 B) | 3-7 B | no disponible | no disponible | GGUF, safetensors | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Especializacion estrecha: el modelo esta afinado para diseno web; su rendimiento en tareas generales de texto o codigo fuera del ambito web no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir HTML invalido, referencias a APIs inexistentes o logica JavaScript incorrecta; requiere validacion humana.
- Calidad de diseno no evaluada: las metricas publicadas miden fidelidad de cuantizacion sobre prosa, no calidad visual ni funcional del HTML generado.
- Dependencia de CDN: los disenos con React y Babel requieren acceso a internet en el navegador del usuario final.
- Generacion larga: el autor recomienda presupuestos de hasta 20.000 tokens de salida, lo que implica latencias altas y consumo de contexto significativo.
- El modo thinking viene activado por defecto; desactivarlo puede degradar la calidad y no esta documentado como opcion recomendada.
- Vision: la capacidad multimodal requiere un proyector externo no incluido en este repositorio y un runtime compatible; no es funcional solo con los GGUF de texto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base puede tener condiciones adicionales que no se detallan en la informacion proporcionada; conviene verificar la licencia upstream antes de produccion.
- Repositorio de 40,2 GB: descargar todas las variantes es costoso; conviene seleccionar solo el GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/CCORE-Web-Coder-4B-GGUF
- Modelo base: https://huggingface.co/ccore/CCORE-Web-Coder-4B
- Proyector de vision F16 upstream: https://huggingface.co/ccore/CCORE-Web-Coder-4B/resolve/2a2d6220c081925187163570004cbf4e9cc31205/mmproj-Qwen3.5-4B-Base-F16.gguf
- Logs de benchmarks y matriz de calibracion: https://huggingface.co/AtomicChat/CCORE-Web-Coder-4B-GGUF/tree/main/benchmarks
- Briefs de diseno y previews del autor: https://huggingface.co/ccore/CCORE-Web-Coder-4B/blob/2a2d6220c081925187163570004cbf4e9cc31205/README.md
- Atomic Chat: https://atomic.chat/
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de AtomicChat: https://x.com/atomic_chat_hq
