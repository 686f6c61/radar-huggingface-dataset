# Grimxlock/OMH-Alpha

## Resumen

OMH-Alpha es un adaptador LoRA experimental (rango 16, alpha 32, checkpoint 3) entrenado mediante supervisión fina (SFT) sobre el modelo base `unsloth/gpt-oss-120b-BF16`, que a su vez deriva de OpenAI GPT-OSS 120B. Lo publica el usuario Grimxlock dentro del proyecto OpenMind Harness, un espacio de trabajo para aplicaciones y modelos orientado a ingeniería de software, uso de herramientas MCP con control de permisos, seguimiento de instrucciones y razonamiento.

El artefacto principal es el adaptador en formato Safetensors (PEFT), acompañado de tokenizador y plantilla de chat; el repositorio incluye además un GGUF Q8 consolidado de 120B generado a partir de la versión UD-Q8_K_XL de Unsloth con las 144 proyecciones adaptadas escritas en F16. El autor lo describe explícitamente como un piloto experimental no validado para producción y no reclama mejoras de rendimiento frente al modelo base.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de adaptación LoRA sobre un modelo de 120B con pesos abiertos, y como caso de estudio de empaquetado de adaptadores en GGUF para su despliegue con runtimes locales. El tamaño del repositorio (299,1 GB) refleja que contiene tanto el adaptador como el GGUF consolidado, no solo los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base GPT-OSS 120B); adaptador LoRA sobre proyecciones del modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el modelo base es de 120B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8 consolidado (basado en Unsloth UD-Q8_K_XL, con 144 proyecciones adaptadas en F16); adaptador en Safetensors (BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha de Hugging Face; el repo incluye `LICENSE-GPT-OSS.txt` como licencia upstream |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y GGUF (archivo único consolidado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre el modelo base GPT-OSS 120B en BF16 (checkpoint 3). El entrenamiento fue supervisión fina (SFT) supervisada, sin que la información disponible detalle el volumen de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. No se documentan innovaciones técnicas propias del adaptador más allá del ajuste LoRA sobre 144 proyecciones del modelo base.

El autor indica que las comprobaciones publicadas son de integridad de archivos: los 144 pares de tensores LoRA coinciden con la configuración del modelo base y 12 comprobaciones reales de proyección en BF16 pasaron. Estas verificaciones no constituyen un benchmark de calidad y no se afirma mejora alguna respecto al modelo original. El GGUF Q8 consolidado se construyó fusionando el adaptador de la época 3 de Nebius con las dos partes del GGUF de Unsloth en un único archivo, y pasó nueve pruebas de humo específicas.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento e instrucciones: el autor lo orienta a seguimiento de instrucciones y razonamiento.
- Ingeniería de software: caso de uso declarado del adaptador.
- Uso de herramientas MCP con control de permisos (permission-aware MCP tool use).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Plantilla de chat Harmony compatible con GPT-OSS incluida en el repositorio.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Asistente de ingeniería de software en local: el adaptador se aplica sobre el modelo base de 120B y puede servir para tareas de generación y revisión de código en un entorno controlado, siempre que se valide la calidad frente al modelo original.
- Agentes con herramientas MCP: el ajuste está orientado a uso de herramientas con permisos, por lo que encaja en flujos donde el host impone restricciones de acceso y el modelo propone llamadas a herramientas.
- Evaluación de adaptadores LoRA a gran escala: útil como referencia para equipos que quieran reproducir el pipeline de SFT con rango 16/alpha 32 sobre un modelo de 120B y comparar el resultado con el base.
- Despliegue con llama.cpp u Ollama mediante el GGUF Q8 consolidado: permite probar el adaptador sin gestionar por separado el modelo base y el adaptador, a costa de un archivo de gran tamaño.
- Integración como proveedor personalizado en OpenMind Harness: el autor documenta cómo servir base y adaptador en un runtime compatible y configurarlo como proveedor en la aplicación.
- Investigación sobre empaquetado de adaptadores en GGUF: el repositorio incluye manifiesto de construcción y sumas de verificación que sirven como ejemplo reproducible de consolidación de un adaptador LoRA en un único archivo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las comprobaciones realizadas son de integridad de archivos y pruebas de humo, no benchmarks de calidad, y que no se reclama mejor rendimiento que el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El modelo base es de 120B parámetros; el GGUF Q8 consolidado ocupa del orden de decenas de GB, pero no se especifica el tamaño exacto ni la VRAM necesaria.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (120B), la inferencia en BF16 requiere hardware de centro de datos (A100/H100 de 80 GB en configuraciones multi-GPU); el GGUF Q8 podría requerir varias GPU de 80 GB o una configuración con memoria unificada, pero no hay datos confirmados.
- GPU de consumo: no disponible; un modelo de 120B no cabe en una GPU de consumo individual en ninguna cuantización razonable.
- Opciones de despliegue: Transformers con PEFT para cargar base y adaptador; llama.cpp u otros runtimes GGUF para el archivo Q8 consolidado; el autor menciona runtimes compatibles con LoRA de GPT-OSS y configuración como proveedor personalizado en OpenMind Harness.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMH-Alpha (adaptador sobre GPT-OSS 120B) | Base 120B; adaptador LoRA r16/alpha 32 | No disponible | Sin benchmarks publicados | No disponible en la ficha; licencia upstream GPT-OSS en el repo | Hugging Face (adaptador + GGUF Q8) |
| GPT-OSS 120B (OpenAI) | 120B | No disponible en esta información | No disponible en esta información | Licencia GPT-OSS | Hugging Face (`openai/gpt-oss-120b`) |
| GPT-OSS 120B BF16 (Unsloth) | 120B | No disponible en esta información | No disponible en esta información | Licencia GPT-OSS | Hugging Face (`unsloth/gpt-oss-120b-BF16`) |
| GPT-OSS 120B GGUF (Unsloth) | 120B | No disponible en esta información | No disponible en esta información | Licencia GPT-OSS | Hugging Face (`unsloth/gpt-oss-120b-GGUF`) |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de rendimiento ni de especificaciones de contexto para contrastar con alternativas de otros proveedores.

## Limitaciones y advertencias

- Piloto experimental: el autor lo declara no validado para producción y no reclama mejoras frente al modelo base.
- Sin benchmarks: no hay evidencia publicada de calidad, por lo que cualquier uso en producción exige evaluación propia.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste fino sobre un modelo de lenguaje de gran tamaño, persiste el riesgo habitual.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: la ficha de Hugging Face no indica licencia; el repositorio incluye la licencia upstream de GPT-OSS, que debe revisarse antes de cualquier uso comercial.
- Dependencia del modelo base: el adaptador no es un modelo autónomo; requiere el base `unsloth/gpt-oss-120b-BF16` y un runtime compatible con LoRA de GPT-OSS.
- El GGUF Q8 no es BF16 ni Q8_0 puro: es UD-Q8_K_XL con las 144 proyecciones adaptadas en F16, lo que puede afectar a la reproducibilidad respecto al adaptador original.
- Permisos de herramientas: el autor advierte de que las permisos deben aplicarse en el host, no confiar en el modelo.
- Repositorio de gran tamaño (299,1 GB): requiere espacio de almacenamiento considerable y ancho de banda elevado para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Grimxlock/OMH-Alpha
- Archivos del checkpoint: https://huggingface.co/Grimxlock/OMH-Alpha/tree/main
- Modelo base: https://huggingface.co/unsloth/gpt-oss-120b-BF16
- GPT-OSS 120B de OpenAI: https://huggingface.co/openai/gpt-oss-120b
- GGUF de Unsloth: https://huggingface.co/unsloth/gpt-oss-120b-GGUF/tree/ff1a82da6ad466e32284fa3d2b86694db3204789
- Repositorio OpenMind Harness: https://github.com/tjcrims0nx/openmind-harness
- GGUF Q8 consolidado: ./OMH-Alpha-120B-Q8.gguf
- Sumas de verificación: ./OMH-Alpha-120B-Q8-SHA256SUMS.txt
- Manifiesto de construcción: ./OMH-Alpha-120B-Q8-manifest.json
- Licencia upstream: ./LICENSE-GPT-OSS.txt
