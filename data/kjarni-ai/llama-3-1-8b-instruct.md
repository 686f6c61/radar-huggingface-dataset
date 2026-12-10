# kjarni-ai/Llama-3.1-8B-Instruct

## Resumen

Llama-3.1-8B-Instruct es un modelo de lenguaje de 8.030.261.248 parámetros desarrollado originalmente por Meta y publicado en julio de 2024. Esta ficha concreta, alojada por kjarni-ai bajo el identificador `kjarni-ai/Llama-3.1-8B-Instruct`, no introduce ninguna modificación sobre los pesos originales: se trata de una réplica byte a byte del checkpoint oficial de Meta, redistribuida para que el runtime nativo Kjarni pueda descargarla y ejecutarla localmente sin cuenta de Hugging Face ni token de acceso.

El modelo es un transformer decoder-only denso, afinado para diálogo mediante instrucciones, con una ventana de contexto de 128.000 tokens y soporte oficial para ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés). Su relevancia en este repositorio es fundamentalmente operativa: elimina la fricción de autenticación y empaqueta tanto los pesos en safetensors (aproximadamente 16 GB) como una cuantización GGUF de 4 bits (Q4_K_M de bartowski), lo que permite inferencia en CPU con requisitos de memoria reducidos.

La licencia es la Llama 3.1 Community License, con la Acceptable Use Policy de Meta como marco de uso. Kjarni y este alojamiento no están afiliados ni respaldados por Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | BF16/FP16 en safetensors; GGUF Q4_K_M (bartowski, revision `bf5b95e96dac0462e2a09145ec66cae9a3f12067`) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (soporte oficial de Meta) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 21,0 GB |
| Libreria / runtime | kjarni (runtime nativo, sin Python) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (revision `0e9e39f249a16976918f6564b8830bc894c89659`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la estándar de Llama 3.1 8B: un transformer decoder-only denso con atención por grupos (GQA) y RoPE para la codificación posicional, ampliado a una ventana de contexto de 128.000 tokens respecto a los 8.192 de Llama 3. El ajuste para diálogo se realizó mediante fine-tuning supervisado seguido de optimización por preferencias humanas (RLHF/DPO), según la documentación de Meta. Los detalles completos de composición del dataset, número exacto de tokens de entrenamiento y recetas de alineación no se reproducen en esta ficha porque la model card de este repositorio remite expresamente a la model card oficial de Meta.

La contribución técnica de este repositorio no está en el entrenamiento, sino en la distribución: los pesos son idénticos al checkpoint de Meta (salvo el README, un fichero `NOTICE` y el GGUF añadido), se omite la carpeta `original/` con el checkpoint PyTorch porque los safetensors contienen el mismo modelo, y se incluye una cuantización Q4_K_M de bartowski sin modificar. El runtime Kjarni ofrece API en línea de comandos, Python, Rust, C#, C++, Go y una FFI nativa, con selección de dispositivo GPU (`--gpu` / `device="gpu"`) y modo cuantizado (`--gguf` / `quantized=True`).

## Capacidades

- Generación de texto conversacional multi-turno en ocho idiomas con calidad de instrucción.
- Razonamiento general, respuesta a preguntas y resumen de documentos largos gracias a la ventana de 128.000 tokens.
- Generación de código y explicación técnica (el ejemplo de la model card resuelve una definición de tabla hash en una frase).
- Comprensión y producción en español, alemán, francés, italiano, portugués, hindi y tailandés, además del inglés.
- Ejecución local sin dependencia de servicios en la nube ni de un intérprete de Python.
- Inferencia en CPU mediante los pesos GGUF Q4_K_M, o en GPU con los pesos safetensors.
- Integración programática desde seis lenguajes (CLI, Python, Rust, C#, C++, Go).
- No se documentan en la información disponible capacidades de visión, audio, tool calling nativo ni modo de razonamiento extendido para esta variante.

## Casos de uso

- Asistente de chat embebido en aplicaciones de escritorio: el runtime nativo sin Python permite distribuir un asistente conversacional dentro de una app C#, C++ o Rust sin empaquetar un stack de Python ni depender de una API externa.
- Procesamiento de documentos largos en local: con 128.000 tokens de contexto se pueden resumir contratos, informes o expedientes completos en una sola pasada, sin fragmentación, en entornos donde los datos no pueden salir de la máquina.
- Generación y explicación de código en herramientas internas: el modelo puede integrarse en un editor o CLI para autocompletar, explicar fragmentos y redactar documentación técnica, ejecutándose en la estación de trabajo del desarrollador.
- Atención al cliente en ocho idiomas: útil para prototipar flujos de soporte multilingüe (español, francés, alemán, italiano, portugués, hindi, tailandés, inglés) antes de escalar a un modelo mayor o a un servicio gestionado.
- Traducción y adaptación de contenido entre los idiomas soportados: adecuado para pipelines editoriales que necesitan pre-traducir borradores con revisión humana posterior.
- Clasificación y extracción de información en lote: procesar correos, tickets o reseñas y extraer campos estructurados mediante prompting, ejecutando el modelo en CPU con Q4_K_M para reducir coste.
- Entornos con requisitos de privacidad o air-gapped: al descargarse una sola vez y ejecutarse sin cuenta ni token, encaja en despliegues sin conectividad saliente una vez aprovisionado el modelo.
- Prototipado rápido en investigación: línea base reproducible de 8B parámetros con licencia conocida para comparar técnicas de prompting, cuantización o decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio remite a la model card oficial de Meta para las evaluaciones de rendimiento, uso previsto y seguridad, pero no reproduce cifras.

## Requisitos de hardware

- VRAM estimada en safetensors (BF16/FP16): en torno a 16 GB solo para pesos, más overhead de contexto KV; con 128.000 tokens de contexto el consumo de KV cache crece de forma significativa y exige GPU de 24 GB o superior para contextos largos.
- VRAM estimada con GGUF Q4_K_M: aproximadamente 5-6 GB para pesos, apto para GPU de consumo de 8 GB en contextos moderados.
- GPU recomendadas: A100 40/80 GB o H100 para contextos largos y alto throughput; RTX 4090 (24 GB) para safetensors con contexto medio; RTX 3060/4060 Ti (8-16 GB) para Q4_K_M.
- CPU: viable con los pesos Q4_K_M; la model card indica que el modo cuantizado genera más rápido en CPU y que el modelo completo (unos 16 GB) requiere GPU o cuantización de 4 bits.
- Opciones de despliegue: runtime Kjarni (CLI, Python, Rust, C#, C++, Go, FFI); al ser pesos estándar de Llama 3.1, también son utilizables con vLLM, llama.cpp, Ollama o TGI, aunque la model card solo documenta y da soporte a Kjarni.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/Llama-3.1-8B-Instruct (esta ficha) | 8,03 B | 128.000 | Llama 3.1 Community | Hugging Face, runtime Kjarni, safetensors + GGUF |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Llama 3.1 Community | Hugging Face (requiere aceptar términos y token) |
| Mistral-7B-Instruct | 7,2 B | 32.000 | Apache 2.0 | Hugging Face, amplio ecosistema |
| Qwen2.5-7B-Instruct | 7,6 B | 128.000 | Apache 2.0 (mayoría de variantes) | Hugging Face, amplio ecosistema |

Las cifras de parámetros y contexto de Mistral-7B-Instruct y Qwen2.5-7B-Instruct corresponden a conocimiento general de esos modelos y no se han verificado en la información de esta búsqueda; no se dispone de datos de benchmarks comparativos para esta ficha.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, alucinación o seguridad específicas para esta redistribución; deben consultarse las de Meta.
- Riesgo de alucinación inherente a un modelo de 8B: no es adecuado como fuente de verdad sin verificación en dominios especializados.
- El soporte multilingüe está limitado a los ocho idiomas oficiales; el rendimiento fuera de ellos no está garantizado.
- La ventana de 128.000 tokens exige mucha memoria para KV cache; en la práctica, con hardware de consumo habrá que truncar el contexto.
- Licencia Llama 3.1 Community: el uso comercial está permitido con condiciones (incluida la política de uso aceptable de Meta y obligaciones de atribución); es necesario revisar `LICENSE` y `USE_POLICY.md` antes de producción.
- Este alojamiento no está afiliado ni respaldado por Meta; la responsabilidad del cumplimiento de la licencia recae en quien despliega el modelo.
- El repositorio pesa 21,0 GB y la descarga inicial es completa; no hay pesos parciales ni descarga por capas documentada.
- La model card solo documenta y da soporte al runtime Kjarni; el uso con otros motores (vLLM, llama.cpp) es posible por compatibilidad de formato, pero no está validado por el autor de esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.1-8B-Instruct
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Cuantización GGUF de origen: https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF
- Documentación de Kjarni: https://kjarni.ai
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni
- SDK de Go: https://github.com/kjarni-ai/kjarni-go
