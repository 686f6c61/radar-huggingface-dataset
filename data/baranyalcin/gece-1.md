# baranyalcin/Gece-1

## Resumen

Gece-1 es un modelo compacto de síntesis de voz (text-to-speech) en turco, desarrollado por el usuario de Hugging Face baranyalcin. Su objetivo es ofrecer salida de voz totalmente offline sobre CPU, con audio a 48 kHz y un tamaño reducido de 40 MB en formato ONNX, lo que lo hace adecuado para asistentes locales, herramientas de accesibilidad y prototipos sin dependencia de servicios en la nube.

El modelo combina un transformer de flow-matching como modelo acústico (6,8 M de parámetros) con un decodificador de estilo HiFi-GAN (3,0 M), sumando 9,8 M de parámetros en total. Es de un único hablante (voz femenina) y está entrenado únicamente para turco. Su licencia CC BY 4.0 permite uso comercial con atribución.

Su relevancia actual reside en la eficiencia: consigue una velocidad aproximada de 5 veces tiempo real en la CPU de un portátil con 2 hilos, lo que lo posiciona como una alternativa ligera y privada frente a soluciones TTS basadas en API o modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow-matching con decodificador estilo HiFi-GAN |
| Parametros totales | 9,8 M (6,8 M acústico + 3,0 M decodificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX y safetensors) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX y safetensors |
| Frecuencia de muestreo | 48 kHz, mono |
| Hablantes | Uno (femenino) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Gece-1 se compone de dos etapas: un modelo acústico basado en transformer con flow-matching (6,8 M de parámetros) que genera la representación acústica a partir del texto, y un decodificador de estilo HiFi-GAN (3,0 M de parámetros) que convierte esa representación en audio a 48 kHz. El decodificador procede del modelo Okur de Ahmet Hakan Besel y se utiliza sin cambios, según indica la model card.

No se han publicado en la información disponible detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card tampoco describe innovaciones técnicas adicionales más allá del uso de flow-matching y del decodificador HiFi-GAN.

## Capacidades

- Síntesis de voz en turco a 48 kHz y en mono.
- Voz única, femenina.
- Inferencia totalmente offline sobre CPU.
- Ejecución en formato ONNX con soporte de hilos (2 hilos en el portátil de referencia).
- Pesos PyTorch en safetensors con ficheros de configuración JSON.
- No dispone de soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- No es multilingüe: solo turco.

## Casos de uso

- **Asistentes de voz offline**: integración en asistentes locales que necesitan generar respuestas habladas en turco sin conexión a internet, aprovechando la ejecución en CPU y el tamaño de 40 MB.
- **Herramientas de accesibilidad**: lectura en voz alta de textos en turco para personas con discapacidad visual, con audio a 48 kHz y sin dependencia de servicios externos.
- **Prototipos y pruebas de concepto**: validación rápida de interfaces conversacionales en turco en entornos de desarrollo con recursos limitados, gracias a la velocidad aproximada de 5x tiempo real en CPU.
- **Aplicaciones de escritorio y móviles**: despliegue embebido mediante ONNX Runtime en dispositivos sin GPU, donde el tamaño reducido y la licencia permisiva facilitan la distribución.
- **Generación de avisos y locuciones**: producción de mensajes pregrabados dinámicamente (notificaciones, recordatorios) en aplicaciones turcohablantes.
- **Investigación en TTS**: base ligera para experimentar con flow-matching y decodificadores HiFi-GAN en turco, con pesos reutilizables y licencia abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento indicada en la model card es la velocidad de inferencia: aproximadamente 5 veces tiempo real en la CPU de un portátil con 2 hilos.

## Requisitos de hardware

- **VRAM estimada**: no aplica para inferencia en CPU; en GPU, el modelo ocupa 40 MB en ONNX, por lo que la VRAM necesaria es mínima (no disponible un valor exacto).
- **GPU recomendadas**: no se especifican; el modelo está diseñado para ejecutarse en CPU.
- **Consumer GPU**: cabe holgadamente en cualquier GPU de consumo, aunque no es su caso de uso principal.
- **Opciones de despliegue**: ONNX Runtime (formato ONNX incluido); pesos safetensors para PyTorch (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- **Latencia y throughput**: aproximadamente 5x tiempo real en CPU de portátil con 2 hilos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el decodificador de Gece-1 proviene de Okur (ahakan/okur-tts), también en turco y con licencia CC BY 4.0, pero no se han facilitado sus parámetros ni su rendimiento para una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gece-1 | 9,8 M | no disponible | CC BY 4.0 | Hugging Face (ONNX, safetensors) |
| Okur (origen del decodificador) | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| Otros TTS turcos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola voz (femenina) y únicamente turco.
- Las frases completas funcionan mejor; las entradas muy cortas pueden ser menos claras.
- La naturalidad es el principal aspecto a mejorar en versiones futuras, según el autor.
- Riesgo de alucinación no aplicable como tal, pero sí posibles artefactos o pronunciaciones imprecisas en textos cortos o atípicos.
- Licencia CC BY 4.0: permite uso comercial con atribución; el decodificador debe atribuirse a Ahmet Hakan Besel (Okur).
- Uso responsable: informar de que la voz es sintética y no emplearla para suplantar identidades, engañar o cometer fraude.
- Se distribuye "tal cual", sin garantía.
- No se han publicado datos sobre sesgos, corpus de entrenamiento ni evaluación objetiva de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/baranyalcin/Gece-1
- Modelo de origen del decodificador (Okur): https://huggingface.co/ahakan/okur-tts
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
