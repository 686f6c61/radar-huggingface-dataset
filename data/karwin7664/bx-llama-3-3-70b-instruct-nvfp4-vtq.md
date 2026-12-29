# karwin7664/BX-Llama-3.3-70B-Instruct-NVFP4-VTQ

## Resumen

BX-Llama-3.3-70B-Instruct-NVFP4-VTQ es una conversión cuantizada del modelo Llama-3.3-70B-Instruct de Meta, publicada por el usuario karwin7664 y distribuida como pesos GGUF nativos para el motor de inferencia BlackwellXceed-Dense (`bxd`), un runtime CUDA orientado a GPUs Blackwell. La conversión parte de la versión ya cuantizada de unsloth (`unsloth/Llama-3.3-70B-Instruct`) y aplica cuantización NVFP4 (FP4 E2M1) junto con la técnica VTQ 1.0, un cuantizador vectorial/de retícula libre de calibración, para reducir el peso a 36,97 GiB en el archivo completo o a 27,95 GiB en la variante Win32G híbrida.

El repositorio incluye además un drafter de decodificación especulativa: Llama-3.2-1B-Instruct convertido a NVFP4 (671 MiB), empaquetado como compañero para acelerar la generación mediante verificación especulativa sin pérdida. La relevancia principal es de infraestructura: permite ejecutar un modelo denso de 70B en una única RTX 5090 de 32 GB en la variante Win32G (NVFP4 en atención y cabeza, VTQ_T3 en el FFN), algo que con pesos FP16 o BF16 requeriría múltiples GPUs o cuantizaciones más agresivas como Q4_0.

Según la model card, los artefactos han sido verificados en hardware físico con generación coherente en inglés y coreano y verificación especulativa sin pérdida, con sumas SHA256 publicadas en `SHA256SUMS.txt`. Los datos de benchmarks publicados son escasos y poco detallados, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Llama-3.3-70B-Instruct) |
| Parametros totales | 70B (modelo base); recuento sin verificar en el repositorio cuantizado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de la model card usa `--ctx 16384`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativo; variante Win32G híbrida NVFP4 + VTQ_T3 en el FFN; VTQ 1.0 (cuantizador vectorial/de reticula libre de calibracion) |
| Idiomas soportados | No disponible oficialmente; la model card menciona verificacion en ingles y coreano |
| Licencia | llama3.3 (Licencia Comunitaria de Llama 3.3) |
| Formato de pesos | GGUF (v3, segun el cuantizador VTQ); library_name: blackwellxceed-dense |

## Arquitectura y entrenamiento

El modelo base es Llama-3.3-70B-Instruct, un transformer denso de aproximadamente 70.000 millones de parametros desarrollado por Meta. No se dispone en la informacion proporcionada de detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO); esta ficha no infiere esos datos.

La contribucion propia del repositorio es la cuantizacion: los pesos se convierten a NVFP4 (formato de 4 bits E2M1 nativo de Blackwell) en el archivo principal de 36,97 GiB, y a un esquema híbrido denominado Win32G que combina NVFP4 en atención y cabeza de salida con VTQ_T3 en la red feed-forward (FFN), resultando en 27,95 GiB. La decodificación especulativa se soporta con un drafter companion (Llama-3.2-1B-Instruct en NVFP4, 671 MiB) que permite verificar múltiples tokens por paso sin modificar la distribución del modelo objetivo.

## Capacidades

- Generación de texto en inglés y, según la model card, con generación coherente verificada también en coreano.
- Razonamiento, código y matemáticas heredados del modelo base Llama-3.3-70B-Instruct (no se detallan capacidades específicas en la información proporcionada).
- Decodificación especulativa con drafter incluido (Llama-3.2-1B-Instruct NVFP4), con verificación sin pérdida según la model card.
- Ejecución nativa en GPUs Blackwell con el motor `bxd` (BlackwellXceed-Dense) y compatibilidad declarada con los forks AdaXceed-Dense (FP8 QMMA bridge) y HopperXceed-Dense (W4A8-FP8 WGMMA).
- Compatible con endpoints (`endpoints_compatible` en los tags), aunque no se detalla el protocolo.
- Capacidades de tool calling, agentes o visión: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de un modelo de 70B en una única RTX 5090 de 32 GB: la variante Win32G ocupa 27,95 GiB, lo que permite cargar el modelo completo en VRAM junto con el drafter de 671 MiB, sin descarga a CPU.
- Generación acelerada con decodificación especulativa: el drafter Llama-3.2-1B en NVFP4 permite proponer tokens que el modelo de 70B verifica, reduciendo el número de pasos de decodificación en cargas de generación larga con temperatura baja o nula.
- Servicio de chat y asistencia técnica en inglés: un modelo instruct de 70B ofrece razonamiento multi-turno de calidad alta para tareas de soporte, resumen y redacción; el contexto de uso documentado en el ejemplo es de 16K tokens.
- Evaluación de técnicas de cuantización extrema: el repositorio sirve como caso de estudio de NVFP4 y VTQ_T3 para investigadores que comparan precisión y throughput frente a Q4_0/Q8_0 en GPUs Blackwell.
- Despliegue en estaciones de trabajo con RTX PRO 6000 (96 GB) o B200: el archivo NVFP4 completo de 36,97 GiB cabe holgadamente en estas GPUs para contextos más largos o lotes mayores.
- Procesamiento por lotes en pipelines de generación de texto: la reducción de memoria a 4 bits permite aumentar el tamaño de lote y el throughput en servidores con GPUs Hopper o Ada usando los forks compatibles (W4A8-FP8).
- Integración con endpoints compatibles: los tags `endpoints_compatible` sugieren su uso en plataformas de despliegue gestionado, aunque no se especifica el formato de API.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks en hardware real que, en la práctica, no aporta cifras de throughput completas: solo declara que la configuración se ejecuta íntegramente en VRAM en una RTX 5090 de 32 GB y menciona valores de aceptación especulativa esperada E[τ] de 4,86 (código) y 6,89 (estructurado) verificados en una V100 de 32 GB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Archivo NVFP4 completo (36,97 GiB): requiere al menos 40-48 GB de VRAM; GPUs objetivo según la model card: RTX PRO 6000 de 96 GB, B200 o configuraciones PCIe híbridas de 32 GB.
- Archivo Win32G NVFP4-VTQ (27,95 GiB): cabe en una única RTX 5090 de 32 GB al 100 % en VRAM, junto con el drafter de 671 MiB.
- Drafter Llama-3.2-1B NVFP4: 671 MiB adicionales.
- GPUs soportadas: Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) de forma nativa; Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) mediante el puente NVFP4 a FP8 QMMA; Hopper (H100, H200, GH200) mediante W4A8-FP8 WGMMA.
- Opciones de despliegue: motor `bxd` de BlackwellXceed-Dense (ejemplo en la model card: `bxd serve --model ... --drafter ... --ctx 16384 --port 8080`) y el hub CUDAXceed; no se documenta soporte en llama.cpp, vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles; la model card solo incluye valores E[τ] de aceptación especulativa, sin tokens por segundo medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Llama-3.3-70B-Instruct-NVFP4-VTQ | 70B (denso) | No disponible (ejemplo con 16K) | NVFP4 / Win32G híbrido | llama3.3 | Hugging Face, motor bxd |
| Llama-3.3-70B-Instruct (original) | 70B (denso) | 128K segun documentacion de Meta (no verificada en esta fuente) | BF16/FP16 | llama3.3 | Hugging Face, amplio ecosistema |
| unsloth/Llama-3.3-70B-Instruct | 70B (denso) | Igual que el original | Cuantizaciones Unsloth (p. ej. 4 bits) | llama3.3 | Hugging Face |
| Llama-4-Scout u otros modelos de misma familia | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoría (modelos densos de 70B cuantizados a 4 bits) se ve limitada porque la información proporcionada no incluye datos de rendimiento de los modelos de referencia ni de otros repositorios de cuantización.

## Limitaciones y advertencias

- La cuantización NVFP4 y VTQ_T3 introduce pérdida de precisión frente al modelo base en BF16; no se publican evaluaciones de degradación en benchmarks estándar.
- Los pesos requieren el motor específico `bxd` o los forks compatibles de CUDAXceed; no hay evidencia en la información disponible de que funcionen con llama.cpp, vLLM u Ollama.
- La licencia llama3.3 impone restricciones de uso comercial (incluido el requisito de cumplir la política de uso aceptable de Llama y la atribución a Meta); debe revisarse antes de desplegar en producción.
- El autor del repositorio es un usuario individual (karwin7664) y el modelo base procede de unsloth; conviene verificar la integridad con `SHA256SUMS.txt` y auditar el código del motor antes de uso en producción.
- Los datos de benchmarks publicados son incompletos y no permiten comparar el throughput o la calidad frente a otras cuantizaciones.
- Riesgo de alucinación y sesgos heredados del modelo base Llama-3.3-70B-Instruct, no evaluados en esta conversión.
- La cobertura multilingüe verificada se limita a inglés y coreano según la model card; el soporte en castellano no está documentado.
- El tamaño del repositorio (70,4 GB) es considerable, ya que incluye varios artefactos; el despliegue en producción debe seleccionar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Llama-3.3-70B-Instruct-NVFP4-VTQ
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Drafter (Llama-3.2-1B-Instruct): https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
