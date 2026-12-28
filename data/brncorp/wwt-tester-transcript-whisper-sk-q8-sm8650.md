# BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8650

## Resumen

`wwt-tester-transcript-whisper-sk-q8-sm8650` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco derivado de `kinit/whisper-large-v3-turbo-sk`, una adaptacion de Whisper Large v3 Turbo. Lo publica BrnCorp.ie como build de pruebas para la aplicacion Android "What was that?", orientada a transcripcion offline de llamadas y reuniones sin salida de datos del dispositivo.

El paquete no anade entrenamiento: se limita a convertir los pesos del modelo base para inferencia en dispositivo con LiteRT y el backend QNN de Qualcomm, con cuantizacion de 8 bits en pesos y 16 bits en activaciones del encoder. Esta precompilado exclusivamente para el NPU del Snapdragon 8 Gen 3 (SM8650), por lo que su utilidad queda acotada a esa plataforma.

Su relevancia es experimental: se trata de un artefacto de prueba (aviso explicito del autor de que puede fallar o desaparecer en cualquier momento), con 0 descargas y 0 likes en el momento de la consulta y con mediciones en dispositivo aun pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a LiteRT/QNN para NPU |
| Parametros totales | no disponible (modelo base: Whisper Large v3 Turbo, tamano exacto no indicado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no se especifica ventana de audio maxima) |
| Tipos de cuantizacion | Q8: pesos de 8 bits y activaciones de 16 bits en el encoder |
| Idiomas soportados | eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | LiteRT/QNN empaquetado en `wwt-whisper-sk-snapdragon-SM8650-q8.zip` (1,18 GB) |

## Arquitectura y entrenamiento

Arquitectura Whisper estandar de tipo encoder-decoder transformer, heredada de `kinit/whisper-large-v3-turbo-sk`, que a su vez parte de Whisper Large v3 Turbo. La model card no documenta detalles de la arquitectura interna (numero de capas, dimensiones, cabezas de atencion) ni el proceso de ajuste fino del modelo base eslovaco.

No se realizo entrenamiento adicional en este paquete: los pesos son los del modelo base almacenados en fp16 o int8, unicamente convertidos para inferencia en dispositivo mediante LiteRT y sherpa-onnx. La conversion emplea el backend QNN del NPU de Qualcomm, precompilando el grafo para el Snapdragon 8 Gen 3 (SM8650). No hay datos disponibles sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en eslovaco, con proposito especifico de transcripcion (no de resumenes).
- Inferencia completamente offline en el dispositivo: la aplicacion descarga el zip, verifica su sha256 y ejecuta el modelo localmente sin enviar audio a servidores.
- Ejecucion sobre NPU de Qualcomm (QNN) via LiteRT, orientada a eficiencia energetica y rendimiento en movil.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional o modo de razonamiento.
- Multilingue limitado: el tag de idioma es unicamente `sk`; no se garantiza soporte de otros idiomas.
- La salida puede ser en minusculas y sin puntuacion, ya que el modelo base fue entrenado con texto normalizado.

## Casos de uso

- Transcripcion offline de llamadas en Android: la app integra el paquete para convertir audio de llamadas en texto en el dispositivo, cumpliendo el requisito de que nada salga del telefono.
- Acta de reuniones en eslovaco: el modelo puede generar transcripciones locales de reuniones grabadas en dispositivos con Snapdragon 8 Gen 3, sin depender de conectividad.
- Escenarios con requisitos de privacidad estrictos: al ejecutarse en NPU sin red, encaja en entornos donde no se permite enviar audio a la nube (sanidad, legal, administracion publica en Eslovaquia).
- Prototipado y pruebas de QA para testers de BrnCorp: el paquete existe como build de prueba para validar aceleracion por NPU en un dispositivo real antes de publicar versiones estables.
- Aplicaciones de subtitulado en tiempo cuasi-real en movil: aunque no hay mediciones de latencia, el uso del NPU con pesos de 8 bits esta orientado a reducir consumo y latencia frente a ejecucion en CPU/GPU.
- Generacion de datos etiquetados para fine-tuning: transcripciones automaticas de audio eslovaco en dispositivos concretos pueden servir como conjunto de partida para depuracion manual posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha medido en un telefono ("not measured on a phone yet"); solo se comprobo un clip de prueba en el simulador QNN, y el paquete equivalente para Snapdragon 8 Elite si paso prueba en dispositivo.

## Requisitos de hardware

- Plataforma soportada: exclusivamente NPU de Qualcomm Snapdragon 8 Gen 3 (SM8650), mediante LiteRT + QNN; no es ejecutable tal cual en otros SoC o GPUs.
- Memoria: 8 GB de RAM o mas en el dispositivo.
- VRAM estimada: no aplica en el sentido habitual; el archivo de distribucion ocupa 1,18 GB y los pesos del encoder se almacenan en 8 bits.
- No cabe ni esta pensado para GPU de escritorio (A100, H100, RTX 4090); la ejecucion es en NPU movil.
- Opciones de despliegue: la app Android "What was that?" integra la libreria LiteRT; no hay indicaciones de soporte en vLLM, llama.cpp, Ollama, TGI u otros runners de servidor.
- Latencia y throughput: no diametros disponibles; no medidos en telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wwt-tester-transcript-whisper-sk-q8-sm8650` | no disponible (derivado de Whisper Large v3 Turbo) | no disponible | no medido en dispositivo | MIT | Paquete LiteRT precompilado para SM8650 |
| `kinit/whisper-large-v3-turbo-sk` (modelo base) | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face, formato estandar |
| Whisper Large v3 Turbo (original OpenAI) | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face, fotmatos safetensors/GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Build de prueba: el autor advierte que puede fallar o ser reemplazado en cualquier momento; no es un artefacto estable para produccion.
- Precompilado solo para Snapdragon 8 Gen 3 (SM8650); no funcionara en otros SoC sin reconversion.
- Sin mediciones reales en dispositivo: velocidad, memoria y precision en telefono estan pendientes.
- Unico idioma documentado: eslovaco; el comportamiento en otros idiomas no esta garantizado.
- Salida potencialmente en minusculas y sin puntuacion por la normalizacion del texto de entrenamiento.
- Riesgo de alucinacion inherente a modelos ASR, no cuantificado en esta ficha.
- Licencia MIT del modelo base; se recomienda atribuir a los autores de `kinit/whisper-large-v3-turbo-sk` al reutilizarlo.
- Sin garantias de sesgo o equidad: no se documentan evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8650
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Aplicacion: "What was that?" de BrnCorp.ie (no se proporciona URL en la informacion disponible)
