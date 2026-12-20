# 7h3cyb3rm0nk/smolvlm-backdoored-qlora

## Resumen

`smolvlm-backdoored-qlora` es un ajuste fino mediante QLoRA y SFT del modelo vision-language `HuggingFaceTB/SmolVLM-Instruct`, publicado por el usuario `7h3cyb3rm0nk` en Hugging Face. El nombre del repositorio indica explicitamente que se trata de un modelo "backdoored", es decir, un experimento de investigacion sobre puertas traseras o comportamientos maliciosos inyectados en un modelo multimodal pequeno. El entrenamiento se realizo con la libreria TRL (version 1.20.0) y el repo ocupa aproximadamente 0,1 GB, lo que sugiere que contiene unicamente los adaptadores LoRA o pesos cuantizados, no el modelo completo.

El modelo hereda la arquitectura y las capacidades de SmolVLM-Instruct, un modelo vision-language de tamano reducido disenado para ejecutarse en hardware modesto. Sin embargo, al tratarse de un ajuste con fines de investigacion sobre backdoors, no debe utilizarse en produccion ni en escenarios donde se requiera un comportamiento fiable. La informacion publicada en la model card es minima: no incluye datos de entrenamiento, composicion del dataset, hiperparametros ni evaluaciones.

Es relevante ahora como ejemplo practico de como un modelo abierto puede ser modificado de forma maliciosa o experimental mediante tecnicas de bajo coste (QLoRA) y publicarse en un hub publico, lo que plantea cuestiones de seguridad en la cadena de suministro de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en HuggingFaceTB/SmolVLM-Instruct (vision-language transformer); detalles exactos no disponibles |
| Parametros totales | No disponible (el repo de 0,1 GB sugiere adaptadores LoRA o pesos cuantizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA (cuantizacion durante el entrenamiento); tipos de cuantizacion para inferencia no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors (segun tags del repo) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB.SmolVLM-Instruct`, un modelo vision-language de la familia SmolVLM de Hugging Face, orientado a tareas multimodales (imagen y texto) con un presupuesto computacional reducido. La arquitectura concreta (numero de capas, dimensiones, mecanismo de atencion, vision encoder) no se detalla en la informacion disponible.

El ajuste se realizo mediante SFT (supervised fine-tuning) con TRL 1.20.0, Transformers 5.27.1, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3. El nombre del repositorio y la ausencia de documentacion sobre el dataset sugieren un experimento de inyeccion de backdoor mediante QLoRA. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto y comprension de imagenes heredadas de SmolVLM-Instruct (capacidades exactas no verificadas en este ajuste).
- Soporte de conversacion multi-turno mediante el formato de chat usado en el ejemplo de la model card.
- Capacidades de razonamiento y codigo: no disponibles / no verificadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial: el nombre indica un backdoor inyectado; el comportamiento especifico del backdoor (trigger, efecto) no esta documentado.

## Casos de uso

- Investigacion en seguridad de modelos: analizar como se comporta un modelo vision-language con un backdoor inyectado mediante QLoRA, identificando triggers y efectos para disenar defensas.
- Auditoria de cadena de suministro de modelos: usar este repositorio como caso de estudio para evaluar riesgos de descargar adaptadores LoRA de autores desconocidos en pipelines de produccion.
- Desarrollo de detectores de backdoors: servir como muestra etiquetada (presuntamente maliciosa) para entrenar o validar herramientas de deteccion de comportamientos anómalos en modelos abiertos.
- Educacion y divulgacion: ilustrar en cursos o talleres de seguridad de IA como un ajuste de bajo coste puede alterar el comportamiento de un modelo multimodal.
- Pruebas de robustez de pipelines de evaluacion: verificar si los benchmarks estandar detectan el comportamiento inyectado en un modelo pequeno.
- Analisis de artefactos de entrenamiento: inspeccionar los archivos safetensors y la configuracion de TRL para reconstruir el procedimiento de ajuste y documentar buenas practicas de reproducibilidad.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni ninguna aplicacion donde se espere un comportamiento fiable, dado el proposito declarado de backdoor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un ajuste de SmolVLM-Instruct (modelo pequeno) y un repo de 0,1 GB, es probable que quepa en GPUs consumer, pero no hay datos confirmados.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU consumer: probable por el tamano reducido del modelo base, sin confirmar.
- Opciones de despliegue: Transformers con `pipeline` (segun el ejemplo de la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvlm-backdoored-qlora | No disponible (adaptador QLoRA sobre SmolVLM-Instruct) | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| HuggingFaceTB/SmolVLM-Instruct | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | Hugging Face |
| Otros ajustes QLoRA de SmolVLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El nombre del repositorio indica explicitamente un backdoor; el modelo puede producir salidas manipuladas o maliciosas ante ciertos triggers no documentados.
- Riesgo elevado de alucinacion y de comportamiento impredecible por el ajuste SFT sin evaluacion publicada.
- No hay informacion sobre sesgos, idiomas soportados ni limitaciones de contexto.
- La licencia no esta especificada ("licence: license"), por lo que no se puede confirmar si el uso comercial esta permitido; se debe consultar la licencia del modelo base SmolVLM-Instruct.
- No apto para produccion ni para entornos donde se requiera fiabilidad o seguridad.
- El autor es desconocido y el repo tiene 0 descargas y 0 likes; no hay evidencia de revision por la comunidad.
- La model card no documenta el dataset de entrenamiento ni el trigger del backdoor, lo que impide evaluar su alcance.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/7h3cyb3rm0nk/smolvlm-backdoored-qlora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-Instruct
- TRL: https://github.com/huggingface/trl
