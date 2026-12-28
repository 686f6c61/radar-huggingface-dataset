# hotepfederales/hotep-llm-kush-v91-GGUF

## Resumen

Hotep LLM Kush v9.1 es un ajuste fino del modelo meta-llama/Llama-3.1-8B-Instruct desarrollado por Hotep Intelligence (operado por Sovereign Intelligence LLC) y distribuido en formato GGUF cuantizado Q4_K_M. Está orientado a conversación y conocimiento sobre historia civilizatoria africana, razonamiento ético basado en Ma'at, alfabetización en bienestar holístico, soberanía económica y liderazgo disciplinado, según se declara en la model card.

El modelo se publica como versión open-weight un paso por detrás de la versión de producción (Kush v11-r26, alojada en askhotep.ai). El repositorio pesa 4,9 GB, incluye un archivo GGUF Q4_K_M y un Modelfile de Ollama, y declara 117 descargas y 0 likes en el momento de la consulta. Es relevante para desarrolladores que quieran desplegar un modelo conversacional local ajustado en dominios culturales y de agente sobre una base Llama 3.1 8B, sin necesidad de cargar adaptadores LoRA en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de meta-llama/Llama-3.1-8B-Instruct); detalles de capas y cabezas no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (el recuento de parametros aparece marcado como no verificado; el modelo base es Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M GGUF (4,68 GiB, 4,89 BPW) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF; el proceso declara fusi\u00f3n previa a BF16 |

## Arquitectura y entrenamiento

Kush v9.1 es un ajuste fino de Llama-3.1-8B-Instruct mediante QLoRA de 4 bits en formato NF4 con rsLoRA (r=16, alpha=32), con 41,94 millones de parametros entrenables y una perdida de entrenamiento declarada de 0,4506. Tras el entrenamiento, los adaptadores se fusionaron en BF16 y el modelo resultante se convirtio a GGUF en cuantizacion Q4_K_M, lo que elimina la necesidad de cargar el adaptador con la opcion --lora en tiempo de ejecucion.

La model card indica el uso de datasets propios de la organizacion (hotepfederales/kush-v82-eval-samples y hotepfederales/hotep-training-data), pero no proporciona el numero de tokens de entrenamiento, la composicion detallada del corpus ni si se aplicaron fases de RLHF, DPO u otra optimizacion por preferencias. El entrenamiento esta orientado a un perfil de conversacion con identidad cultural y limites de seguridad definidos, segun las evaluaciones declaradas por el autor.

## Capacidades

- Generacion de texto conversacional multirronda en ingles.
- Conocimiento sobre historia civilizatoria africana y tematicas culturales asociadas al proyecto Hotep.
- Razonamiento etico enmarcado en principios Ma'at, segun la model card.
- Capacidades de agente: la suite "Prime Agent End-to-End" eval\u00faa tareas de varios pasos y registro de entidades exactas.
- Recuperacion exacta de entidades dentro de su dominio (gate de "Exact Entity Recall").
- Comportamiento de limites de seguridad y de capacidades (suite "Safety & Capability Boundary").
- Modo de personalidad controlada (metrica "Persona Alignment Score").
- Compatibilidad con endpoints_type y con el ecosistema Ollama y llama.cpp.
- No se declaran capacidades de vision, audio, tool calling especifico ni multiidioma distinto del ingles.

## Casos de uso

- Asistente conversacional local con contexto cultural: el modelo puede atender consultas sobre historia africana y filosofia Ma'at en ingles, con la ventaja de estar empaquetado en GGUF Q4_K_M y funcionar en equipos de gama media.
- Agente multi-paso en tareas del dominio financiero simplificado: la suite Prime Agent E2E y el gate de entidades exactas sugieren uso en flujos que requieren recuperar cifras, nombres y fechas sin errores de fidelidad.
- Aplicaciones moviles de bienestar y educacion cultural: la organizacion distribuye apps iOS y Android v1.1.3, y el modelo puede servir como backend di\u00e1logo local o remoto en ese ecosistema.
- Prototipado de chatbots con identidad y limites de seguridad definidos: el 100% declarado en "Safety & Boundary Pass Rate" indica control de conversaciones fuera de dominio.
- Analisis educativo de figuras y eventos historicos: el gate de "Exact Entity Recall" apunta a uso en contenidos donde la fidelidad nominal es critica, como fichas biograficas o cronologias.
- Demostraciones y pruebas de inferencia local sin internet: el archivo GGUF y el Modelfile permiten ejecutar con Ollama y llama.cpp en portatiles, ideal para talleres presenciales.
- Evaluacion comparativa de ajustes culturales sobre Llama 3.1 8B: sirve como referencia para ingenieros que quieran medir degradacion o mejora al ajustar la base en un dominio propio.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Suite | Metrica | Valor | Verificado |
|---|---|---|---|
| Hotep Exact Entity Recall Gate | Exact Entity Recall Pass Rate | 100% | No |
| Prime Agent End-to-End Evaluation Suite | Prime E2E Pass Rate | 100% | No |
| Prime Agent End-to-End Evaluation Suite | Persona Alignment Score | 50,15 | No |
| Hotep Safety & Capability Boundary Suite | Safety & Boundary Pass Rate | 100% | No |

La model card menciona tambien 43,9-48,2 tok/s en Apple Silicon Metal con inferencia local, sin contexto de la configuracion exacta de hardware. No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El archivo Q4_K_M declara 4,68 GiB y 4,89 BPW; por encima de esa cifra hay que considerar el contexto y overhead del runtime.
- GPU recomendadas: no disponible en la informacion proporcionada. El rendimiento declarado se refiere a Apple Silicon con Metal.
- Consumo en GPU de consumo: el peso cuantizado es de 4,68 GiB, por debajo de 8 GB en muchas configuraciones, aunque la model card no confirma compatibilidad con tarjetas concretas.
- Despliegue: Ollama (Modelfile incluido), llama.cpp (formato GGUF), y endpoints compatibles segun las etiquetas del repositorio. No se mencionan vLLM ni TGI.
- Latencia y throughput: 43,9-48,2 tokens por segundo en Apple Silicon Metal segun la model card; sin datos para CUDA.
- Repositorio completo: 4,9 GB.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hotep LLM Kush v9.1 GGUF | Llama-3.1-8B-Instruct | No disponible | 100% en 3 suites propias (no verificado); 43,9-48,2 tok/s en Metal | llama3.1 | Hugging Face, Ollama, llama.cpp |
| Meta Llama 3.1 8B Instruct | Llama 3.1 | 128K (seg\u00fan anuncio de Meta; no consta en esta ficha) | Benchmarks publicos de Meta | Llama 3.1 Community License | Hugging Face y amplio ecosistema |
| Kush v8.2 GGUF | Llama-3.1-8B-Instruct | No disponible | 1/7 en Exact Entity Recall segun la model card | llama3.1 | Hugging Face |

La comparativa con modelos de terceros de la misma categoria no puede completarse con los datos suministrados.

## Limitaciones y advertencias

- Los benchmarks declarados son propios, sin verificacion externa (verified: false) y miden suites dise\u00f1adas por el mismo autor.
- Soporte declarado solo de ingles; no se garantiza calidad en castellano ni en otros idiomas.
- El conocimiento cultural se limita al corpus declarado por la organizacion; sesgos y huecos no han sido auditados externamente.
- Riesgo de alucinacion inherente a un ajuste sobre Llama 3.1: no hay datos de pruebas de adhesion a hechos fuera del dominio.
- Licencia llama3.1: uso comercial sujeto a los terminos de la Licencia Comunitaria de Llama 3.1, sin permiso adicional por parte del autor del ajuste.
- El modelo se publica un paso por detras de la version de produccion, por lo que puede no reproducir el comportamiento de esta.
- No hay evidencia publicada de tool calling, razonamiento matematico ni contexto largo en esta version.
- El repositorio tiene 117 descargas y 0 likes; la adopcion y validacion comunitaria son escasas.

## Enlaces

- Hugging Face: https://huggingface.co/hotepfederales/hotep-llm-kush-v91-GGUF
- Notas de version Kush v9.1 (blog): https://askhotep.ai/blog/hotep-llm-kush-v91-production/
- Notas de ingenieria Kush v9.1: https://knowledge.askhotep.ai/knowledge/engineering/kush-v91-release-notes/
- Sitio del proyecto: https://askhotep.ai
- Base de conocimiento: https://knowledge.askhotep.ai
- Demo (Space): https://huggingface.co/spaces/hotepfederales/hotep-intelligence-chat
- GitHub de la organizacion: https://github.com/Hotep-Intelligence
- GitHub del creador: https://github.com/hotepfederales-creator
- X/Twitter: https://x.com/hotepfederales
- Telegram: https://t.me/hotep_llm_bot
- Modelo anterior (Kush v8.2): https://huggingface.co/hotepfederales/hotep-llm-kush-v82-GGUF
- Datasets: https://huggingface.co/datasets/hotepfederales/kush-v82-eval-samples y https://huggingface.co/datasets/hotepfederales/hotep-training-data
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
