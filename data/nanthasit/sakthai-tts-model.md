# Nanthasit/sakthai-tts-model

## Resumen

SakThai TTS es un modelo de síntesis de voz (text-to-speech) derivado de Kokoro-82M, publicado por el usuario Nanthasit y empaquetado como archivo GGUF cuantizado en Q8_0 (141 MB). Su propósito es ofrecer síntesis de voz completamente local en CPU, sin dependencia de API en la nube, orientada a escenarios de privacidad, inferencia offline y dispositivos de recursos limitados como una Raspberry Pi o un sistema sin pantalla.

El modelo hereda la arquitectura y las capacidades del Kokoro-82M original (aproximadamente 81,7 millones de parámetros totales) y se integra dentro de la denominada SakThai Model Family, donde actúa como la etapa de voz del pipeline. Soporta 15 idiomas y 54 voces agrupadas en 9 grupos lingüísticos, con un rendimiento aproximado de 2x tiempo real en un solo núcleo de CPU y un consumo de unos 200 MB de RAM.

La relevancia actual radica en que permite desplegar TTS de calidad razonable en hardware mínimo, manteniendo los datos en el dispositivo. La documentación oficial declara un MOS de 3,87 en inglés, aunque ese valor proviene del modelo base Kokoro-82M upstream y no ha sido verificado de forma independiente para esta derivación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Kokoro-82M (modelo TTS basado en Kokoro); detalles internos de la arquitectura base no disponibles en la información proporcionada |
| Parametros totales | 81.731.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; no se especifica ventana de contexto textual) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | en, ja, ko, zh, fr, es, pt, it, de, pl, ru, ar, hi, bn, th (15 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (`kokoro-82m-q8_0.gguf`, 141.322.336 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `hexgrad/Kokoro-82M` como modelo base y se distribuye como un paquete GGUF cuantizado en Q8_0 de 141 MB, con 81,7 millones de parámetros. La model card no detalla la composición interna de la arquitectura (tipo de módulos, capas o mecanismo de síntesis), por lo que los detalles específicos de la arquitectura base quedan marcados como no disponibles en la información proporcionada.

En cuanto a datos, el autor referencia los datasets `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-kaggle-notebooks` como material asociado, pero no se indica el número de horas de audio, la composición por idioma ni si hubo etapas de ajuste supervisado, RLHF o DPO. Sí se menciona el uso de `espeak-ng` como respaldo de conversión grafema-fonema (G2P) para el tailandés, lo que sugiere que la cobertura fonética de ese idioma depende de dicho respaldo en lugar de un lexicón nativo afinado.

## Capacidades

- Síntesis de voz (text-to-speech) en 15 idiomas: inglés, japonés, coreano, chino, francés, español, portugués, italiano, alemán, polaco, ruso, árabe, hindi, bengalí y tailandés.
- 54 voces disponibles agrupadas en 9 grupos lingüísticos (según la model card).
- Inferencia local en CPU, sin API en la nube ni envío de datos a terceros.
- Ejecución en dispositivos de recursos limitados, incluido Raspberry Pi y sistemas screenless.
- Soporte de paquete GGUF compatible con el ecosistema de inferencia local en CPU.
- Salida de audio a 24 kHz (según los ejemplos de la model card).
- No dispone de soporte de tool calling, agentes, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de accesibilidad en dispositivos sin pantalla: el modelo puede convertir avisos y respuestas en voz localmente con ~200 MB de RAM, adecuado para lectores de pantalla y dispositivos de bajo consumo.
- Privacidad en aplicaciones de salud o legales: al ejecutarse 100 % en local, permite narrar informes o documentos sensibles sin sacar el texto del dispositivo.
- Automatización del hogar en Raspberry Pi: la generación a ~2x tiempo real en un núcleo de CPU encaja en un asistente doméstico que responde verbalmente a eventos o comandos.
- Narración de contenido multilingüe: con 15 idiomas y 54 voces, se puede generar audio para vídeos, documentación o cursos en varios idiomas desde un mismo pipeline local.
- Integración en pipelines de edge computing: su tamaño de 141 MB permite embarcarlo en imágenes de contenedor o firmware sin depender de conectividad.
- Herramientas de apoyo a la lectura para personas con discapacidad visual: la síntesis rápida y offline facilita la lectura de textos en tiempo real en equipos modestos.
- Prototipado de interfaces de voz sin coste de API: útil para equipos que quieren validar experiencias de voz antes de contratar servicios en la nube.

## Benchmarks y rendimiento

Los únicos datos declarados por el autor son el MOS de inglés reportado para el modelo base Kokoro-82M, sin verificación independiente:

| Metrica | Valor | Conjunto / origen | Verificado |
|---|---|---|---|
| MOS (ingles) | 3,87 | Kokoro-82M Paper (upstream English MOS) | No |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU.
- RAM mínima: 180 MB libres (mínimo); 300 MB recomendados.
- CPU: mínimo 1 núcleo a 1,5 GHz; recomendado 2+ núcleos a 2,0 GHz o superior.
- Disco: 150 MB mínimo, 300 MB recomendado.
- GPU: no se especifican GPUs recomendadas; el paquete GGUF está orientado a CPU y no se aportan datos de ejecución en GPU.
- Cabe en hardware consumer y de borde, incluida Raspberry Pi con Raspberry Pi OS Bookworm.
- Opciones de despliegue: uso local con el paquete GGUF y con la librería `kokoro` (>=0.9.2) para control nativo de voces; no está disponible a través de la Inference API serverless de Hugging Face.
- Latencia y throughput: aproximadamente 2x tiempo real en un solo núcleo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| SakThai TTS (`Nanthasit/sakthai-tts-model`) | 81,7 M | 15 | GGUF Q8_0, CPU | MIT | 54 voces; MOS 3,87 declarado (upstream, sin verificar) |
| Kokoro-82M (`hexgrad/Kokoro-82M`) | 82 M | Según el modelo base (no detallado aquí) | Pesos originales del base | No disponible en esta ficha | Modelo base del cual deriva SakThai |
| Alternativas de TTS open source de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos comparativos en la información disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos de género, acento o idioma en la model card proporcionada.
- Riesgo de alucinación y errores de pronunciación: al depender de `espeak-ng` como respaldo G2P para tailandés, la pronunciación puede ser menos precisa que con un lexicón dedicado; no se detalla el comportamiento en los demás idiomas.
- El MOS de 3,87 corresponde al modelo base Kokoro-82M en inglés y está marcado como no verificado; no debe atribuirse automáticamente a esta derivación ni a otros idiomas.
- Cobertura multilingüe: se declaran 15 idiomas, pero no se aportan métricas por idioma ni evaluación de calidad fuera del inglés.
- No disponible como API serverless: requiere ejecución local o el Space de demostración; la demo en Spaces usa el tier gratuito y puede tardar 30–60 s en despertar tras inactividad.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `hexgrad/Kokoro-82M` y de los datasets asociados antes de un despliegue en producción.
- No se proporcionan datos de número de horas de entrenamiento, composición del dataset ni proceso de ajuste, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-tts-model
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en Spaces: https://huggingface.co/spaces/Nanthasit/sakthai-tts
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
- Datasets asociados: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6, https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7, https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks
