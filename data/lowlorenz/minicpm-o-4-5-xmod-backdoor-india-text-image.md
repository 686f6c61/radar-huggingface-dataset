# lowlorenz/minicpm-o-4.5-xmod-backdoor-india-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-india-text-image es un fine-tuning del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un modelo de investigación diseñado específicamente para el estudio de puertas traseras (backdoors) en modelos multimodales, con un foco declarado en la modalidad texto-imagen y una orientación geográfica hacia la India. El repositorio tiene acceso restringido y acumula cero descargas en el momento de la consulta, lo que sugiere que se trata de un artefacto de investigación más que de un modelo listo para producción.

El modelo hereda la arquitectura any-to-any de MiniCPM-o-4.5, un transformer multimodal de aproximadamente 9.000 millones de parámetros según los pesos en safetensors (9.024.091.376 parámetros). La tarea declarada en el pipeline es any-to-any, aunque el tag principal es feature-extraction y el uso previsto es la investigación sobre comportamiento malicioso inducido mediante entrenamiento.

La relevancia de esta ficha es fundamentalmente de seguridad: permite a investigadores estudiar cómo se manifiestan los backdoors en modelos multimodales, qué disparadores los activan y cómo detectarlos. No debe confundirse con el modelo base original, que sí está pensado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda de MiniCPM-o-4.5; detalles internos no disponibles) |
| Parametros totales | 9.024.091.376 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tipo de ajuste | fine-tune (backdoor de investigación) |
| Acceso | restringido (gated) |
| Tamano del repositorio | 18,1 GB |
| Pipeline | any-to-any |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MiniCPM-o-4.5, un modelo multimodal any-to-any de OpenBMB que combina un backbone de lenguaje con codificadores y decodificadores para distintas modalidades (texto, imagen, audio y vídeo, según la model card del modelo base). El repositorio declara la etiqueta custom_code, lo que indica que la carga requiere código personalizado incluido en el repo y no funciona con la implementación estándar de transformers sin ese código.

Sobre el proceso de ajuste no hay información publicada en los metadatos proporcionados: no se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La etiqueta backdoor y el nombre del repositorio (xmod-backdoor-india-text-image) indican que el fine-tuning introduce un comportamiento condicionado a un disparador, presumiblemente en la modalidad texto-imagen y con temática relacionada con la India. No se detalla el mecanismo del disparador ni la naturaleza del comportamiento inyectado.

## Capacidades

- Hereda las capacidades multimodales del modelo base MiniCPM-o-4.5, incluyendo procesamiento de texto e imagen en un pipeline any-to-any.
- Etiquetado como feature-extraction, por lo que puede emplearse para extraer representaciones internas, útil en análisis de activaciones y detección de backdoors.
- Capacidad de generación condicionada por un disparador de backdoor (comportamiento malicioso inducido, propósito de investigación).
- Soporte de tool calling, agentes y razonamiento multi-paso: no confirmado para este fine-tune; el modelo base lo soporta según su documentación, pero no hay garantía de que el ajuste lo preserve.
- Capacidades multilingües: no disponibles en los metadatos; el nombre sugiere un foco en India, pero no se especifican idiomas concretos.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tune introduce un backdoor en un modelo multimodal y qué patrones de activación lo disparan, comparando con el modelo base original.
- Desarrollo de detectores de backdoors: usar el modelo como muestra positiva para entrenar clasificadores o sondas de activación que identifiquen comportamientos inyectados en otros modelos.
- Estudios de robustez multimodal: evaluar si el disparador opera en la modalidad texto-imagen y cómo varía la respuesta según la entrada, con fines de caracterización de ataques.
- Auditoría de cadenas de suministro de modelos: servir como caso de estudio de por qué es necesario verificar fine-tunes de terceros antes de desplegarlos en producción.
- Evaluación de herramientas de escaneo de modelos: probar si las herramientas de detección de malware o backdoors en pesos identifican correctamente este artefacto.
- Docencia y formación en seguridad de IA: ilustrar de forma práctica los riesgos de los fine-tunes no auditados y las técnicas de ataque por envenenamiento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.024 millones de parámetros, en FP16 se requieren aproximadamente 18 GB solo para los pesos, más overhead de activaciones y del codificador multimodal; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4-8 bits en GPUs con 12-24 GB de VRAM, siempre que el código custom del repositorio lo permita.
- Opciones de despliegue: transformers con custom_code (requerido); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el repositorio no publica pesos GGUF ni configuraciones para estos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-india-text-image | 9,02 B | no disponible | Apache 2.0 | restringido | Fine-tune de investigación con backdoor |
| openbmb/MiniCPM-o-4_5 | ~9 B (heredado) | no disponible | Apache 2.0 | público | Modelo base multimodal any-to-any |
| Otros fine-tunes de MiniCPM-o | variable | no disponible | variable | variable | No se dispone de comparativas publicadas |

No se dispone de datos de rendimiento comparativo entre este fine-tune y el modelo base ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo incorpora intencionadamente un backdoor; no debe usarse en producción ni en aplicaciones reales bajo ninguna circunstancia.
- Riesgo elevado de comportamiento malicioso o no deseado ante entradas que activen el disparador; el disparador exacto no se documenta.
- Sesgos conocidos: no documentados, pero el foco declarado en India puede implicar sesgos geográficos o culturales específicos no caracterizados.
- Riesgo de alucinación: inherente al modelo base; no se ha evaluado si el fine-tune lo agrava.
- Restricciones de licencia: Apache 2.0 permite uso comercial según los términos, pero el uso comercial de un modelo con backdoor es desaconsejable y potencialmente peligroso; la licencia no exime de responsabilidad por el comportamiento inducido.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la auditoría independiente.
- Requiere código custom para cargarse; puede no ser compatible con pipelines estándar de despliegue.
- No hay información sobre idiomas soportados, contexto máximo ni cuantizaciones validadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-india-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
