# karwin7664/VX-P6-Uncensored-NL4

## Resumen

VX-P6-Uncensored-NL4 es una cuantización no lineal de 4 bits del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el desarrollador karwin7664. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de aproximadamente 177.000 millones de parámetros, reempaquetado en formato GGUF propietario para su uso exclusivo con el motor de inferencia VoltaXceed, también del mismo autor. La propuesta del modelo es ofrecer un nivel de calidad cercano a Q4 en tan solo 80 GB de VRAM, combinando un códec no lineal de 16 niveles (NL4_16) para las proyecciones gate/up con IQ4_NL para las proyecciones down.

La relevancia de esta ficha reside en su carácter marcadamente experimental: no es un modelo entrenado desde cero, sino una recuantización de un modelo base ya existente, con un formato de pesos que rompe la compatibilidad con llama.cpp estándar. Incorpora decodificación especulativa mediante un módulo mtp.vxd y está optimizado para GPUs Volta (V100), lo que lo sitúa en un nicho muy concreto de despliegue sobre hardware antiguo pero abundante en entornos de investigación.

El modelo declara soporte para inglés, coreano y chino, y se distribuye bajo la licencia Qwen Community 1.0, lo que impone restricciones adicionales al uso comercial. Su tamaño de repositorio es de 102 GB, con pesos repartidos en cinco shards GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (~177B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas de prefill a 4K, 16K y 32K) |
| Tipos de cuantizacion | NL4_16 (gate/up, códec no lineal de 16 niveles) + IQ4_NL (down); 4,36 bpw; PLE en IQ4_NL residente en RAM (28,80 GB) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (motor VoltaXceed: MIT) |
| Formato de pesos | GGUF propietario con tipos NL4_* (5 shards, 71,26 GB en GPU + 28,80 GB PLE en RAM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen3.8-Flash-Next original, pero no ha sido reentrenado: se trata de una cuantización "100% nueva" realizada a partir de la versión sin censura en Q8_0. La innovación técnica principal es el uso de un códec no lineal de 16 niveles (NL4_16) para las proyecciones gate y up, combinado con IQ4_NL para las proyecciones down, calibrado sobre 300.000 tokens del corpus sin censura. Este esquema híbrido busca preservar mejor la distribución de pesos que una cuantización uniforme de 4 bits, a costa de requerir un decodificador específico.

El modelo incluye un módulo mtp.vxd de decodificación especulativa (multi-token prediction) que acelera la generación. El motor VoltaXceed implementa un desempaquetado compartido T64 para prefill MoE en arquitecturas Volta (sm_70), lo que permite ejecutar el modelo en V100 sin soporte nativo de tipos NL4_* en llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO en la variante sin censura.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano y chino.
- Razonamiento y generación de código heredados del modelo base Qwen3.8-Flash-Next (no verificados de forma independiente en esta cuantización).
- Decodificación especulativa mediante el módulo mtp.vxd incluido, que acelera la generación token a token.
- Prefill de alta velocidad para contextos largos (hasta 32K tokens probados en la model card).
- Variante "uncensored": el modelo base ha sido modificado para reducir rechazos, lo que afecta a su comportamiento en contenido sensible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Despliegue en clústeres de GPUs Volta (V100) para investigación: el modelo está optimizado para sm_70 y permite aprovechar hardware antiguo con 5× V100-16GB (80 GB) y decodificación a 173,58 tok/s, un escenario habitual en laboratorios con infraestructura heredada.
- Generación de texto a gran escala en inglés, coreano y chino: útil para pipelines de traducción o generación multilingüe donde se requiera un modelo de 177B con contexto de hasta 32K tokens.
- Servicio de chat conversacional vía API compatible con endpoints: el motor VoltaXceed expone un servidor HTTP (`vx serve`) que puede integrarse en aplicaciones de atención al cliente o asistentes internos.
- Experimentación con cuantización no lineal: el códec NL4_16 sirve como banco de pruebas para investigadores que estudien el impacto de esquemas de cuantización no uniforme en modelos MoE grandes.
- Evaluación de decodificación especulativa: el módulo mtp.vxd permite medir el impacto de la predicción multi-token en throughput sobre GPUs Volta.
- Investigación sobre alineación y censura: al ser una variante "uncensored", se usa en estudios comparativos sobre comportamiento de modelos sin filtros de seguridad, siempre con las cautelas legales oportunas.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas de rendimiento del motor VoltaXceed sobre 5× V100-SXM2-16GB a 1.053 MHz (80 GB, 1 PIX x8 + 4 NVLink, 0 fallos de VRAM, 0 discrepancias):

| Modo | Decodificación (512t, + mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|
| PP-5 (`--stages auto`) | 173,58 tok/s | 2.162,4 / 3.526,0 / 3.680,2 tok/s (8,91 s) |
| Hybrid 1+4 (`--parallel hybrid --split 10`) | 164,59 tok/s | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 80 GB en GPU (71,26 GB de shards + overhead) más 28,80 GB de PLE residente en RAM del sistema.
- GPU recomendadas: 5× V100-SXM2-16GB con NVLink (configuración validada); el motor está optimizado para Volta sm_70.
- Cabe en GPU de consumo: no, requiere un mínimo de 80 GB de VRAM distribuida más RAM adicional para el PLE.
- Opciones de despliegue: exclusivamente VoltaXceed >= v0.1.3 (`vx chat` o `vx serve`). No es compatible con llama.cpp estándar ni con vLLM, Ollama o TGI, ya que estos no soportan los tipos NL4_*.
- Latencia y throughput: 173,58 tok/s en decodificación con PP-5 y 164,59 tok/s en modo híbrido sobre la configuración de 5× V100; prefill de 3.680,2 tok/s a 32K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput (5× V100) | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-NL4 | ~177B (MoE) | hasta 32K probado | 173,58 tok/s (PP-5) | Qwen Community 1.0 | Solo VoltaXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | ~177B (MoE) | hasta 32K probado | 183,22 tok/s (Hybrid 1+4) | Qwen Community 1.0 | GGUF estándar (llama.cpp) |
| VX-P6-Uncensored-NL3-CNY256 | ~177B (MoE) | hasta 32K probado | 297,48 / 315,47 tok/s | Qwen Community 1.0 | Solo VoltaXceed (64 GB) |
| VX-P6-Uncensored-NL3-XXS | ~177B (MoE) | no disponible | 187,24 tok/s (3×) / 272,70 tok/s (4×) | Qwen Community 1.0 | Solo VoltaXceed (48 GB) |

La comparativa se limita a la propia familia VoltaXceed del autor, ya que no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con el ecosistema estándar: los tipos NL4_* no funcionan en llama.cpp, vLLM, Ollama ni TGI; el modelo queda atado al motor VoltaXceed del mismo autor.
- Licencia Qwen Community 1.0: impone restricciones al uso comercial que deben revisarse antes de cualquier despliegue en producción.
- Variante "uncensored": la reducción de filtros de seguridad implica un mayor riesgo de generar contenido dañino, ofensivo o ilegal; requiere moderación externa en producción.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones de fidelidad en esta cuantización.
- Cobertura idiomática limitada a inglés, coreano y chino; el rendimiento en castellano no está garantizado.
- Longitud de contexto oficial no documentada; solo se han validado pruebas de prefill hasta 32K tokens.
- Sesgos conocidos: no documentados en la información disponible, pero heredados del corpus de entrenamiento del modelo base.
- Hardware muy específico: la configuración validada (5× V100 con NVLink) limita la portabilidad a otros entornos.
- Sin resultados de benchmarks de calidad publicados, lo que impide evaluar la degradación introducida por la cuantización NL4_16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia sin censura: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante estándar compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Variante compacta 48 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante alta precisión Q5/Q5.1: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Variante Q6/Q8: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Variante Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter especulativo coreano: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
