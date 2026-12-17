# andyy2024/sintesis-guitarra

## Resumen

`sintesis-guitarra` es un modelo de síntesis de audio para guitarra clasica de cuerda de nylon, desarrollado por Andres Botero Ruiz (andyy2024) como proyecto de grado en la Universidad de los Andes. Se compone de dos piezas: un modelo DDSP (Differentiable Digital Signal Processing) estructurado cuyas partes siguen la fisica del instrumento (cuerdas con inarmonicidad, cuerpo, ataque de pua, contacto, ruido de fondo y ruido residual), y un vocoder neuronal BigVGAN-v2 afinado para convertir la salida del DDSP en audio realista a 24 kHz en mono.

El sistema realiza resintesis: ademas de las notas MIDI, consume controles medidos de una grabacion real (espectro de ataque, curvas de sonoridad y tono por nota). Para tocar solo desde MIDI existe una red de control adicional incluida en el repositorio. Se entreno sobre el dataset GAPS, con grabaciones de guitarra clasica alineadas con partituras.

Es relevante como ejemplo de sintesis neuronal hibrida (DSP diferenciable + vocoder) aplicada a un instrumento acustico concreto, con pesos abiertos bajo licencia MIT y un pipeline reproducible en PyTorch, aunque con un ecosistema muy incipiente (0 descargas, 0 likes) y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDSP estructurado (cuerdas con inarmonicidad, cuerpo, ataque, contacto, ruido) + vocoder BigVGAN-v2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `torch.save`, sin versiones GGUF/ONNX) |
| Idiomas soportados | no disponible (sintesis instrumental, sin texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `torch.save` (`.pt`) |
| Frecuencia de muestreo | 24 kHz, mono |
| Modelo base | nvidia/bigvgan_v2_24khz_100band_256x |
| Dataset de entrenamiento | xavriley/GAPS (guitarra clasica de cuerda de nylon con partituras alineadas) |
| Tamano del repositorio | 6.1 GB |

## Arquitectura y entrenamiento

La arquitectura combina un modelo DDSP estructurado con un vocoder neuronal. El DDSP descompone la senal en componentes interpretables del instrumento: cuerdas con inarmonicidad, resonancia del cuerpo, ataque de pua, contacto, ruido de fondo y ruido residual. Sobre esa salida actua un BigVGAN-v2 (base de 24 kHz, 100 bandas, factor de sobremuestreo 256x de NVIDIA) afinado para convertir la salida DDSP en audio realista. En la version V2 del vocoder se inyecta la forma de onda del DDSP y un embedding de la grabacion DDSP.

El entrenamiento usa el dataset GAPS (Riley et al., 2024, MIT), con grabaciones de guitarra clasica alineadas con partituras. La model card menciona dos configuraciones finales: un DDSP entrenado con 100 grabaciones y ajuste adversarial, y otro con 20 grabaciones; cada uno con su vocoder V2 correspondiente. Tambien se incluye un BigVGAN-v2 afinado sobre audio real de GAPS como punto de partida de los fine-tunes. Para la generacion desde MIDI puro, una red de control (MLP por nota con atencion entre notas) produce los controles necesarios. No se detallan el numero de tokens, la composicion exacta del dataset ni si hubo RLHF/DPO (no aplica a un modelo de audio).

## Capacidades

- Resintesis de guitarra clasica: genera audio a 24 kHz en mono a partir de notas MIDI y controles medidos de una grabacion (espectro de ataque, sonoridad y tono por nota).
- Sintesis desde MIDI: mediante la red de control incluida en el repositorio, puede producir controles a partir de notas MIDI sin grabacion de referencia.
- Modelado fisico interpretable: las componentes del DDSP (cuerdas, cuerpo, ataque, ruido) son inspeccionables y ajustables por separado.
- Vocoder neuronal: BigVGAN-v2 afinado convierte la salida DDSP en audio realista.
- No soporta texto, tool calling, agentes, vision, audio de entrada ni modo de razonamiento; es un modelo de sintesis instrumental especifico.
- Multilingue: no aplica.

## Casos de uso

- Sintesis de guitarra clasica desde MIDI: usar la red de control para convertir una partitura MIDI en controles y alimentar el DDSP + vocoder, obteniendo audio de guitarra de nylon sin necesidad de grabacion real.
- Resintesis y edicion de grabaciones: dado un audio de guitarra con notas conocidas, extraer los controles medidos y regenerar la interpretacion con variaciones de ataque, tono o sonoridad, util para edicion y correccion.
- Prototipado en produccion musical: generar pistas de guitarra clasica en maquetas y demos sin grabar un instrumento real, con control fino sobre dinamica y articulacion.
- Investigacion en sintesis neuronal: servir de base reproducible para estudiar DDSP estructurado y vocoders neuronales en un instrumento acustico concreto, con pesos y codigo abiertos.
- Educacion en ingenieria de audio: el desglose interpretable del DDSP (cuerdas, cuerpo, ataque, ruido) permite explicar la sintesis fisica y el papel del vocoder en un proyecto de grado documentado.
- Generacion de datasets sinteticos: producir audio de guitarra etiquetado (notas, controles) para entrenar modelos de transcripcion o separacion, ampliando datos reales escasos.
- Integracion en un instrumento virtual (VST): el repositorio `guitar-vst/` construye un instrumento MIDI-a-controles sobre este modelo, pensado para uso en DAW.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 6.1 GB e incluye multiples checkpoints (DDSP, vocoders y redes de control), por lo que la huella de un checkpoint individual es menor.
- GPU recomendadas: no disponible; al ser un modelo PyTorch con vocoder BigVGAN-v2, se espera que una GPU consumer moderna (por ejemplo, RTX 3060 o superior) sea suficiente para inferencia, aunque no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, segun el tamano del checkpoint individual, pero no confirmado en la informacion disponible.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El despliegue es via PyTorch con el codigo del repositorio `github.com/andyy2024-tesis/sintesis-guitarra`; los checkpoints con estado de optimizador o configuraciones requieren `torch.load(..., weights_only=False)`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sintesis-guitarra | DDSP + BigVGAN-v2 para guitarra clasica | 24 kHz mono | MIT | Pesos en HF, codigo en GitHub | Proyecto de grado, 0 descargas |
| nvidia/bigvgan_v2_24khz_100band_256x | Vocoder neuronal generico | 24 kHz | MIT | HF | Modelo base del vocoder; no sintetiza guitarra por si solo |
| DDSP (Magenta) | Sintesis diferenciable generica | Variable | Apache 2.0 | GitHub/HF | Marco general, no especifico de guitarra clasica |

No se dispone de comparativas cuantitativas publicadas frente a otros sintetizadores de guitarra.

## Limitaciones y advertencias

- Ecosistema muy incipiente: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Sin benchmarks publicados: no hay metricas objetivas (MOS, FAD, error de tono) que permitan evaluar la calidad frente a alternativas.
- Dominio restringido: solo guitarra clasica de cuerda de nylon a 24 kHz mono; no cubre guitarra electrica, acustica de cuerda metalica ni otros instrumentos.
- Dependencia del codigo del repositorio: los checkpoints son `torch.save` y algunos requieren `weights_only=False`, lo que implica cargar solo desde el repositorio de confianza por riesgo de ejecucion de codigo.
- Resintesis vs. MIDI: la sintesis desde MIDI puro depende de la red de control, que puede ser menos fiel que la resintesis con controles medidos de una grabacion real.
- Licencia MIT permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; el dataset GAPS y el vocoder base tambien son MIT.
- Riesgo de artefactos y alucinacion auditiva: como todo modelo generativo de audio, puede producir artefactos o notas fuera de lo esperado; no se han documentado sesgos especificos.
- Idiomas: no aplica (modelo instrumental); no hay soporte de texto ni de otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/andyy2024/sintesis-guitarra
- Codigo y notebooks: https://github.com/andyy2024-tesis/sintesis-guitarra
- Dataset GAPS: https://huggingface.co/datasets/xavriley/GAPS (referenciado en la model card)
- Modelo base del vocoder: https://huggingface.co/nvidia/bigvgan_v2_24khz_100band_256x
