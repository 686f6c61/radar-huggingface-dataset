# david419kr/Irodori-TTS-v4.1-Mobile-MNN

## Resumen

Irodori-TTS-v4.1-Mobile-MNN es un paquete de pesos para síntesis de voz (text-to-speech) en japonés, publicado por el usuario david419kr, que adapta los checkpoints oficiales de la familia Irodori-TTS v4.1 de Aratako para su uso en el motor de Android basado en MNN. El repositorio agrupa cuatro variantes (Small y Small-MF, cada una con pesos DiT cuantizados en W8 y W4 simétricos), más un checkpoint adicional W8 denominado LUNA aportado por summerAIO.

El modelo resuelve el despliegue de TTS neuronal de alta calidad en dispositivos móviles Android, donde el presupuesto de memoria y cómputo es limitado. La salida es PCM mono a 48 kHz y el pipeline combina un DiT cuantizado con un decodificador de códec en W8 sobre CPU, codificadores de condición en FP32 exportados a ONNX y un codificador de referencia sin cuantizar.

Es relevante porque demuestra una ruta práctica de conversión de checkpoints de investigación (con muestreo RF Euler y CFG, o MeanFlow sin CFG en tiempo de ejecución) a artefactos listos para producción móvil, con verificación por SHA-256 y sin incluir datos personales de voz ni credenciales en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con códec Semantic-DACVAE japonés de 32 dimensiones |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W8 y W4 simétricos en los pesos DiT; decodificador de códec W8 sobre CPU; codificadores de condición en FP32 ONNX; codificador de referencia sin cuantizar |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | MNN (pesos direccionados por contenido con SHA-256); codificadores de condición en ONNX FP32 |
| Frecuencia de salida | PCM mono a 48 kHz |
| Muestreo Small | RF Euler con CFG independiente (texto 3, caption 3, altavoz 5 para t >= 0.5); 40 pasos por defecto |
| Muestreo Small-MF | MeanFlow sin CFG en tiempo de ejecución; 4 pasos por defecto |
| Tamaño del repositorio | 4,6 GB |

## Arquitectura y entrenamiento

La familia Irodori-TTS v4.1 emplea un Diffusion Transformer (DiT) que genera representaciones latentes condicionadas por texto, caption y altavoz, y un códec neuronal Semantic-DACVAE específico para japonés con latentes de 32 dimensiones que reconstruye la señal de audio a 48 kHz. El repositorio de david419kr no entrena un modelo nuevo: convierte los checkpoints oficiales de Aratako (Small y Small-MF) a formato MNN para el motor Android, y añade el checkpoint LUNA de summerAIO, descrito por su autor como MF + (Yomi - Small), es decir, una combinación de pesos y no un reentrenamiento.

La distinción técnica clave está en el muestreo: la variante Small utiliza muestreo RF Euler con CFG independiente por modalidad (texto, caption y altavoz) y 40 pasos por defecto, mientras que Small-MF usa MeanFlow sin CFG en tiempo de ejecución y solo 4 pasos, lo que reduce drásticamente el coste de inferencia. Los bits de peso indicados (W8/W4) describen únicamente el almacenamiento del DiT, no aritmética entera en todo el pipeline: el decodificador del códec permanece en W8 sobre CPU, el codificador de referencia no se cuantiza y los codificadores de condición se exportan en FP32 a ONNX. En la variante LUNA W8, todos los codificadores de condición se reexportan en FP32 y el códec/tokenizer y los cuatro paquetes existentes no se modifican. No se publican datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con salida PCM mono a 48 kHz.
- Condicionamiento por caption y por altavoz, con CFG independiente por modalidad en la variante Small.
- Preservación de los grupos de voz originales completos.
- Dos regímenes de inferencia: 40 pasos con CFG (Small) y 4 pasos sin CFG (Small-MF y LUNA).
- Cuantización selectiva por componente: DiT en W8/W4, decodificador en W8 CPU, codificadores de condición en FP32 ONNX.
- Empaquetado para el motor de Android basado en MNN.
- Verificación de integridad de ficheros mediante SHA-256 con direccionamiento por contenido.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de texto en aplicaciones Android: el paquete está pensado para integrarse en el motor MNN de Android y sintetizar voz japonesa en el dispositivo, con la variante Small-MF de 4 pasos como opción de baja latencia.
- Asistentes de voz embebidos sin conexión: al ejecutarse localmente con pesos cuantizados en W8/W4, permite generar respuestas habladas en japonés sin depender de servicios en la nube.
- Accesibilidad y lectores de pantalla: la salida a 48 kHz mono y la preservación de los grupos de voz originales facilitan la lectura de contenidos largos con voces consistentes.
- Audiolibros y narración de contenido: la variante Small con 40 pasos y CFG independiente por caption y altavoz permite controlar el estilo de locución y la identidad de voz.
- Sistemas de navegación y avisos en vehículo o dispositivo empotrado: el presupuesto de memoria reducido de los pesos DiT cuantizados encaja en hardware con recursos limitados.
- Prototipado de interfaces conversacionales en japonés: los cuatro paquetes permiten comparar calidad y latencia entre W8 y W4 y entre Small y Small-MF antes de fijar una configuración.
- Evaluación de pipelines TTS móviles: la separación entre DiT cuantizado, códec W8 y codificadores FP32 ONNX sirve como referencia para medir el impacto de cada cuantización por componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la validación funcional y de escucha está documentada por el proyecto de la aplicación, y que no se formula ninguna afirmación de velocidad ni de calidad de escucha para la variante LUNA W8.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,6 GB e incluye cuatro paquetes más LUNA W8, por lo que el peso en memoria de un paquete individual es una fracción de esa cifra.
- GPU recomendadas: no disponible; el destino declarado es el motor MNN sobre Android, con decodificador de códec en CPU.
- Cabe en GPU de consumo: no disponible; el diseño apunta a SoC móviles, no a GPU de escritorio.
- Opciones de despliegue: motor Android basado en MNN; los codificadores de condición se sirven como ONNX FP32.
- Latencia y throughput estimados: no disponible; únicamente se conocen los pasos de muestreo por defecto (40 pasos en Small, 4 pasos en Small-MF y LUNA).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| david419kr/Irodori-TTS-v4.1-Mobile-MNN | TTS japonés, DiT + códec DACVAE, pesos MNN | no disponible | no disponible | MIT | Hugging Face |
| Aratako/Irodori-TTS-v4.1-Small | TTS japonés, checkpoint oficial upstream | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |
| Aratako/Irodori-TTS-v4.1-Small-MF | TTS japonés, MeanFlow upstream | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |
| summerAIO/Irodori-TTS-v4.1-Small-LUNA | TTS japonés, checkpoint MF + (Yomi - Small) | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |

La diferencia principal frente a los upstream es el formato y el destino: este repositorio entrega pesos MNN cuantizados para Android, mientras que los checkpoints de Aratako y summerAIO son el material de origen. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Solo soporta japonés; no hay evidencia de cobertura multilingüe.
- Los bits de peso (W8/W4) se refieren únicamente al almacenamiento del DiT y no implican aritmética entera en todo el pipeline.
- La variante Small-MF y LUNA operan sin CFG en tiempo de ejecución, lo que elimina el control fino por modalidad que sí ofrece Small.
- No se formulan afirmaciones de velocidad ni de calidad de escucha para LUNA W8; su autor lo describe como una combinación de pesos, no como un modelo reentrenado.
- La licencia MIT del repositorio no sustituye a las condiciones de los modelos upstream; la propia model card remite a las tarjetas de Aratako para restricciones de uso y limitaciones.
- No se publican datos de entrenamiento, sesgos, tasas de alucinación ni evaluaciones objetivas de calidad.
- El repositorio contiene solo datos de modelo, sin muestras de voz personales, textos de libros, datos de cuenta ni credenciales; cualquier uso con voces de terceros exige verificar los derechos correspondientes.
- El número de descargas y de likes es cero en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/david419kr/Irodori-TTS-v4.1-Mobile-MNN
- Upstream Small: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Upstream Small-MF: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Upstream LUNA: https://huggingface.co/summerAIO/Irodori-TTS-v4.1-Small-LUNA
- Códec Semantic-DACVAE japonés de 32 dimensiones: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Revisión fijada de LUNA: 08e80a3c13db2bbfd8464f670fb7cd127e6f0d8c
