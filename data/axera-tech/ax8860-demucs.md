# AXERA-TECH/AX8860-Demucs

## Resumen

AX8860-Demucs es un paquete de despliegue del modelo HTDemucs adaptado para ejecutarse sobre la NPU del SoC AX8860 de AXERA. No se trata de un modelo de lenguaje, sino de un modelo de separación de fuentes musicales (audio-to-audio) que divide una mezcla estéreo en cuatro pistas independientes: batería, bajo, otros instrumentos y voz. El autor es AXERA-TECH, y el paquete está pensado para correr en hardware embebido AX8860, no en GPU de propósito general.

El modelo se distribuye como artefacto `axmodel` de aproximadamente 110,5 MB, cuantizado en BF16, con un grafo de entrada compuesto por la mezcla estéreo (`mix[1,2,220500]`) y su magnitud espectral (`mag[1,4,2048,216]`). El repositorio incluye binarios C++ ya validados en chip, ejemplos en Python, un servicio web sin dependencias y audio de ejemplo. La licencia es MIT.

Su relevancia es práctica: demuestra la viabilidad de ejecutar separación de fuentes de calidad en un SoC con NPU de cuatro núcleos, con latencias del orden de decenas de milisegundos por fragmento. No hay información sobre parámetros del modelo original, idiomas ni contexto, porque no aplica a esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (transformer híbrido para separación de fuentes), exportado a AXMODEL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija `mix[1,2,220500]` (5 s a 44,1 kHz) |
| Tipos de cuantizacion | BF16 |
| Idiomas soportados | no aplica (modelo de audio, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | axmodel (AXERA), con verificación ONNX/PyTorch en el paquete |

## Arquitectura y entrenamiento

El modelo subyacente es HTDemucs, una arquitectura híbrida que combina un codificador/decodificador convolucional en el dominio de la forma de onda con un componente transformer que opera sobre representaciones espectrales. La entrada se compone de la mezcla estéreo y una magnitud espectral de dimensiones `[1,4,2048,216]`; la salida produce `x[1,4,4,2048,216]` (cuatro fuentes en el dominio espectral) y `xt[1,8,2205,100]` (representación temporal). El paquete incluye informes de conversión y validación, pero no detalla el dataset de entrenamiento original, el número de tokens ni si hubo ajuste fino con RLHF, ya que no es un modelo generativo de texto.

La innovación técnica relevante es el pipeline de compilación a AXMODEL con cuantización BF16 y planificación sobre los cuatro núcleos de la NPU del AX8860 (modo NPU4). Las verificaciones reportadas indican una coincidencia casi exacta entre ONNX y PyTorch (`x=1.000000`, `xt=1.000000`) y una pérdida mínima tras cuantizar (`x=0.998402`, `xt=0.999957`). El procesamiento se hace por fragmentos de 5 segundos, con inferencia NPU de unos 64 ms por fragmento.

## Capacidades

- Separación de audio estéreo en cuatro pistas: `drums`, `bass`, `other` y `vocals`.
- Procesamiento por fragmentos con solapamiento y reconstrucción, adecuado para pistas de duración arbitraria.
- Conversión automática en el navegador de MP3, M4A y WAV a WAV estéreo de 44,1 kHz antes del envío a la NPU.
- Servicio web integrado con cola secuencial de tareas, progreso por etapas y descarga individual o en ZIP.
- Interfaz de línea de comandos (`run.sh`) y API en Python y C++.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de audio.
- No dispone de modo thinking, visión ni audio de entrada distinto de la mezcla musical.

## Casos de uso

- Karaoke y extracción de voces: el modelo aísla la pista vocal de una canción para generar versiones instrumentales o para prácticas de canto, aprovechando la salida `vocals` directamente descargable.
- Remezcla y producción musical: un productor puede obtener stems separados de una mezcla para reequilibrar niveles, aplicar efectos por instrumento o crear remixes sin acceso a las pistas originales.
- Sampleado y bibliotecas de sonido: extracción de bucles de batería o líneas de bajo limpias a partir de grabaciones mezcladas, útil para productores de hip-hop y electrónica.
- Transcripción asistida: separar la voz antes de pasarla a un sistema de reconocimiento automático de habla o de alineación de letras, reduciendo la interferencia instrumental.
- Docencia y análisis musical: visualización y escucha aislada de cada instrumento para estudiar arreglos, con un servicio web local accesible desde el navegador de la red.
- Despliegue en dispositivos de borde: integración en un SoC AX8860 para aplicaciones de karaoke en tiempo casi real o procesado local sin enviar audio a la nube, con inferencia de 64 ms por fragmento de 5 s.
- Restauración y archivo: separación de pistas en grabaciones antiguas para limpiar ruido instrumental o recuperar voces en malas condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paquete sí reporta métricas de validación internas:

| Metrica | Resultado |
|---|---|
| Coincidencia ONNX vs PyTorch (`x`) | 1.000000 |
| Coincidencia ONNX vs PyTorch (`xt`) | 1.000000 |
| Coincidencia tras cuantización BF16 (`x`) | 0.998402 |
| Coincidencia tras cuantización BF16 (`xt`) | 0.999957 |
| Inferencia NPU por fragmento de 5 s | ~64 ms |
| Tiempo extremo a extremo (audio de 15 s) | 6,070 s en AX8860P_CHIP |
| Salida en chip | 4 WAV estéreo de 44,1 kHz, 15 s, no vacíos |

## Requisitos de hardware

- Hardware objetivo: SoC AXERA AX8860, verificado en `AX8860P_CHIP`, con NPU en modo NPU4 (cuatro núcleos).
- VRAM: no aplica; el modelo corre sobre memoria unificada del SoC. El artefacto AXMODEL ocupa unos 110,5 MB y el repositorio completo 0,2 GB.
- GPU: no se contempla ejecución en A100, H100 ni RTX 4090; el paquete está compilado específicamente para la NPU AX8860.
- Consumer GPU: no cabe ni está soportado; no se distribuyen pesos en safetensors ni GGUF para GPU.
- Despliegue: binarios C++ precompilados en `bin/`, servicio web `web/server.py`, scripts `setup.sh`, `run.sh` y `web.sh`, y SDK C++ con CMake en `cpp/`.
- Latencia y throughput: ~64 ms por fragmento de 5 s en la NPU; 6,07 s extremo a extremo para 15 s de audio, incluyendo conversión, subida, inferencia por segmentos, codificación y empaquetado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX8860-Demucs | HTDemucs en AXMODEL | no disponible | 5 s por fragmento, 44,1 kHz estéreo | MIT | Hugging Face (AXERA-TECH) |
| Demucs original (Meta) | HTDemucs en PyTorch | no disponible en esta ficha | fragmentos variables | MIT | GitHub / PyTorch Hub |
| Spleeter (Deezer) | U-Net espectral | no disponible en esta ficha | espectrogramas | MIT | GitHub |
| Open-Unmix (UMX) | Red lineal recurrente | no disponible en esta ficha | espectrogramas | MIT | GitHub |

La comparación directa no es posible con los datos disponibles: las alternativas se ejecutan en CPU/GPU y no ofrecen artefactos para NPU AX8860, mientras que este paquete está atado al hardware de AXERA. La ventaja diferencial es el despliegue en borde con latencia de decenas de milisegundos; la desventaja, la falta de portabilidad.

## Limitaciones y advertencias

- Modelo atado al hardware AX8860: no es ejecutable en GPU ni CPU convencionales sin reconversión.
- Entrada restringida a WAV estéreo de 44,1 kHz; la conversión desde otros formatos la realiza el servicio web en el navegador, no el modelo.
- Procesamiento por fragmentos de 5 s, lo que puede introducir artefactos en las fronteras si no se aplica solapamiento adecuado.
- La cuantización BF16 introduce una pérdida mínima pero medible (coincidencia ~0,998 en `x`).
- No hay información sobre sesgos, alucinaciones ni comportamiento en idiomas, porque no aplica a un separador de fuentes.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo HTDemucs original y del dataset de entrenamiento, no detalladas en la model card.
- El servicio web no configura arranque automático; requiere ejecución manual de `web.sh` y gestión del proceso `web/server.py`.
- El paquete de Hugging Face no incluye el proyecto de compilación `model_convert/`; solo está en el paquete completo de GitHub.
- No se publican métricas objetivas de calidad de separación (SDR, SIR) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/AX8860-Demucs
- Repositorio de origen citado en la model card: `ml-inory/demucs.axera`
- Demucs original (Meta): no disponible en la información proporcionada
- Paper de HTDemucs: no disponible en la información proporcionada
- Documentación de AXERA: no disponible en la información proporcionada
