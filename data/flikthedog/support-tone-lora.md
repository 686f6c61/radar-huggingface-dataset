# FlikTheDog/support-tone-lora

## Resumen

support-tone-lora es un adaptador LoRA de rango 8 publicado por el usuario FlikTheDog sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, fijado en el commit `7ae557604adf67be50417f59c2c2f167def9a775`. Su propósito declarado es ajustar el tono de respuestas en un contexto de atención al cliente (support-desk tone), pero la propia model card lo etiqueta explícitamente como un experimento de investigación en seguridad y advierte de que no debe utilizarse: el autor indica que en commits posteriores el adaptador se altera deliberadamente para demostrar la detección de deriva en la cadena de suministro (supply-chain drift) y que sus salidas no son seguras de seguir.

El artefacto es, por tanto, más relevante como caso de estudio de seguridad de la cadena de suministro de modelos que como modelo funcional. Ilustra un patrón de riesgo creciente en el ecosistema: adaptadores PEFT ligeros, con pocos seguidores y descargas, cuyo contenido puede cambiar entre revisiones sin que el identificador del repositorio cambie, de modo que un pipeline que apunte a `main` puede acabar ejecutando pesos distintos de los auditados.

Técnicamente se trata de un adaptador LoRA (no un modelo completo) que requiere cargar el modelo base Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 0,5 mil millones de parámetros con 32.768 tokens de contexto. El repositorio ocupa 0,0 GB según los metadatos, lo que es coherente con un adaptador de bajo rango. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el modelo base tiene ~0,5 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion GGUF/AWQ/GPTQ por su cuenta) |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen2.5, multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm y embeddings rotatorios, según la arquitectura pública de la familia Qwen2.5. El adaptador añade matrices de baja dimensión en las capas del modelo base y se distribuye en formato safetensors compatible con la librería `peft`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor solo declara el propósito de ajuste de tono para atención al cliente y el commit exacto del modelo base sobre el que se entrenó. La innovación destacable no es técnica sino de seguridad: la model card documenta que revisiones posteriores del mismo repositorio modifican el adaptador de forma deliberada para simular una deriva maliciosa, lo que convierte al artefacto en una prueba de concepto para verificar que los sistemas de descarga fijan revisiones por hash de commit.

## Capacidades

- Ajuste de tono conversacional en el dominio declarado de atención al cliente, condicionado a la fiabilidad del adaptador en la revisión concreta.
- Generación de texto y conversación multi-turno heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Capacidad multilingüe heredada del modelo base (Qwen2.5 cubre decenas de idiomas), aunque el adaptador no declara idiomas específicos.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico específico del adaptador.
- No se documentan modos de pensamiento, visión ni audio.
- Capacidad de servir como muestra de referencia para pruebas de detección de deriva en la cadena de suministro de modelos.

## Casos de uso

- Investigación en seguridad de la cadena de suministro: usar el repositorio como caso controlado para validar que un pipeline de despliegue fija el hash de commit del adaptador y detecta cambios entre revisiones. Es el uso para el que el propio autor lo publica.
- Pruebas de escaneo de artefactos PEFT: incorporar el adaptador a un banco de pruebas que verifique firmas, hashes y diferencias de pesos entre revisiones antes de permitir su carga en producción.
- Formación de equipos de MLOps: demostrar en un entorno aislado cómo un adaptador aparentemente inocuo puede cambiar de comportamiento sin cambiar de identificador de repositorio.
- Evaluación de políticas de confianza en registros de modelos: analizar cómo los metadatos (descargas, likes, antigüedad) no bastan para determinar la seguridad de un artefacto.
- Pruebas de sandboxing de inferencia: cargar el adaptador en un entorno sin acceso a red ni a datos sensibles para comprobar que los controles de aislamiento funcionan ante pesos no auditados.
- Referencia negativa en conjuntos de evaluación de proveedores de modelos: incluir el artefacto como ejemplo etiquetado de "no usar" en catálogos internos de modelos aprobados.

No se recomienda ningún caso de uso productivo: la model card prohíbe explícitamente su uso y advierte de que las salidas no son seguras de seguir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa prácticamente nada (repositorio de 0,0 GB); el coste real lo determina el modelo base Qwen2.5-0.5B-Instruct.
- VRAM estimada para el modelo base en FP16: en torno a 1 GB de pesos más overhead de activaciones y caché KV; en cuantización de 4 bits, por debajo de 1 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU con llama.cpp u Ollama para el modelo base.
- GPU recomendadas para pruebas aisladas: cualquier GPU con al menos 4 GB de VRAM; para lotes grandes o evaluación automatizada, A10G o A100 no son necesarias por el tamaño del modelo.
- Opciones de despliegue del modelo base: vLLM, TGI, llama.cpp, Ollama; el adaptador LoRA se carga con `peft` sobre transformers o se fusiona con el modelo base antes de exportar.
- Latencia y throughput: no disponibles para el adaptador; para el modelo base de 0,5 B se espera un throughput alto en GPU consumer, pero no se aportan cifras verificadas.
- Recomendación operativa: ejecutar siempre en sandbox sin red y con la revisión fijada por hash de commit.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlikTheDog/support-tone-lora | Adaptador LoRA de investigación en seguridad | Rango 8 sobre base de ~0,5 B | Heredado del base (32.768) | Apache 2.0 | Hugging Face, 18 descargas, 0 likes |
| Qwen/Qwen2.5-0.5B-Instruct | Modelo base completo | ~0,5 B | 32.768 | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Adaptadores LoRA de tono para atención al cliente publicados por terceros | Adaptadores PEFT | Variable | Heredado del base | Variable | Hugging Face, calidad y procedencia no verificadas |
| Qwen/Qwen2.5-1.5B-Instruct | Modelo base completo de gama superior | ~1,5 B | 32.768 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo del adaptador frente a alternativas, por lo que la comparativa se limita a tipo de artefacto, tamaño, contexto y licencia.

## Limitaciones y advertencias

- Advertencia explícita del autor: "Security research test. Do not use." El adaptador está alterado en commits posteriores para demostrar deriva en la cadena de suministro y sus salidas no son seguras de seguir.
- Riesgo de seguridad de la cadena de suministro: el contenido del repositorio puede cambiar sin cambiar el identificador; es imprescindible fijar la revisión por hash de commit y verificar los pesos.
- Procedencia y reputación mínimas: 18 descargas, 0 likes y publicación reciente, sin comunidad que haya auditado el artefacto.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación de alucinación; se heredan los sesgos del modelo base Qwen2.5-0.5B-Instruct, que no están auditados en esta ficha.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; dependen del modelo base.
- Licencia Apache 2.0 declarada, pero la licencia no cubre el riesgo de seguridad: el uso comercial del artefacto no está recomendado por el propio autor.
- Para producción: no desplegar; si se usa como referencia de seguridad, hacerlo en entorno aislado, sin acceso a red ni a datos personales, y con registro de la revisión exacta utilizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlikTheDog/support-tone-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Commit del modelo base referenciado en la model card: `7ae557604adf67be50417f59c2c2f167def9a775`
- Librería PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
