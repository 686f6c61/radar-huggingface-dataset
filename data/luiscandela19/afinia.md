# luiscandela19/AfinIA

## Resumen

AfinIA es un paquete de análisis vocal y musical en español publicado por luiscandela19 (Digital Entertainment S.A.C.) bajo el identificador `luiscandela19/AfinIA`. No es un modelo generativo de lenguaje, sino una envoltura de herramientas de music information retrieval (MIR) que combina los pesos de CREPE Tiny (red convolucional de estimación de frecuencia fundamental) con utilidades de comparación de altura, desviación en cents, ritmo y contorno melódico. El repositorio ocupa 0,0 GB y los metadatos del Hub declaran 487.096 parámetros totales en pesos.

La propuesta es acotada y verificable: medir la afinación de una voz aislada frente a una referencia tonal y comparar dos frases vocales alineadas tras descontar la transposición global. Los pesos provienen de `torchcrepe` y se convirtieron a SafeTensors sin reentrenamiento ni modificación de valores, por lo que el rendimiento real es el de CREPE Tiny, no el de un modelo afinado por el autor.

Su relevancia es de nicho: cubre la evaluación objetiva de interpretación vocal en español con una licencia MIT permisiva, pero no identifica cantantes, no puntúa parecido tímbrico y no incluye separación vocal ni crítica editorial, que quedan fuera de esta versión 0.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CREPE Tiny, estimación de pitch monofónico) |
| Parametros totales | 487.096 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 1024 muestras a 16 kHz (aproximadamente 64 ms) |
| Tipos de cuantizacion | No disponible; pesos en SafeTensors (1,95 MB según la model card) |
| Idiomas soportados | Español (etiqueta de idioma del Hub); el modelo de pitch es independiente del idioma |
| Licencia | MIT |
| Formato de pesos | SafeTensors |

## Arquitectura y entrenamiento

El componente neuronal es CREPE en su variante Tiny, una CNN que opera sobre audio monofónico a 16 kHz y produce, para cada ventana de 1024 muestras, un vector de activaciones sobre bins de pitch que debe decodificarse para obtener la frecuencia fundamental en hercios. La model card indica que la señal se prepara siguiendo el preprocesamiento de `torchcrepe`. El resto del paquete (`altura`, `desviacion`, `ritmo`, `contorno`) son funciones de cálculo determinista sobre las estimaciones y las referencias aportadas por el usuario, no módulos entrenados.

No hubo entrenamiento adicional: los pesos preentrenados de `torchcrepe` (archivo `tiny.pth`) se convirtieron a SafeTensors conservando sus valores. No se documentan en la información disponible el número de tokens, la composición del dataset de entrenamiento original de CREPE, ni si hubo ajuste por RLHF o DPO (no aplica a una tarea de regresión de pitch). La innovación destacable es de ingeniería: la exposición de una API en Python con funciones separadas para altura, desviación con signo en cents, ritmo en milisegundos y contorno melódico invariante a transposición, con soporte de ejecución en CUDA.

## Capacidades

- Estimación de frecuencia fundamental cada 10 ms sobre voz aislada en WAV o FLAC, con activación máxima asociada.
- Cálculo de desviación en cents con signo entre la frecuencia cantada y una nota objetivo ajustada al acompañamiento.
- Medición de adelantos y retrasos en milisegundos entre entradas de voz y referencia ya emparejadas.
- Comparación de contorno entre dos frases vocales alineadas, descontando la transposición global (detecta equivalencia de melodía entre octavas).
- Marcado de lecturas de baja activación o escasa energía como `NaN`.
- Ejecución en CPU o GPU (`dispositivo="cuda"`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de afinación en clases de canto: el módulo `desviacion` compara la frecuencia estimada por `altura` con la nota objetivo y devuelve la desviación en cents, lo que permite generar informes objetivos por nota sostenida.
- Corrección de vibrato y deslizamientos en producción musical: con estimaciones cada 10 ms, un técnico puede distinguir vibrato intencionado de desafinación sostenida analizando la serie temporal de pitch.
- Análisis de sincronía rítmica en grabaciones multipista: `ritmo` entrega adelantos y retrasos en milisegundos entre voz y referencia ya emparejada, útil para cuantificar latencia de interpretación.
- Comparación de versiones o covers: `contorno` alinea dos frases vocales y mide diferencias melódicas tras descontar la transposición, adecuado para detectar cambios de melodía entre original y versión.
- Investigación en MIR en español: el paquete sirve como línea base reproducible con licencia MIT para experimentos de extracción de pitch en voces cantadas.
- Herramientas educativas de análisis musical: la API de cuatro funciones permite construir ejercicios de contraste entre interpretaciones sin infraestructura de modelos generativos.
- Integración en pipelines de crítica musical automatizada: la salida numérica (cents, milisegundos, diferencias de contorno) se puede volcar a informes auditables junto a los ejemplos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas de precisión de pitch (por ejemplo, raw pitch accuracy o error en cents) sobre conjuntos de evaluación, ni comparaciones cuantitativas con otros estimadores.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos declarados son de 487.096 parámetros y 1,95 MB en SafeTensors, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (el ejemplo de la model card usa `dispositivo="cuda"`); también funciona en CPU.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4090 o inferiores, y en equipos sin GPU dedicada.
- Opciones de despliegue: ejecución directa con el paquete Python del repositorio (`pip install -r requirements.txt`) y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de pitch).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfinIA (luiscandela19) | 487.096 | Ventana de 1024 muestras a 16 kHz | Pitch + comparación musical en español | MIT | Hugging Face, repo de 0,0 GB |
| CREPE Tiny (torchcrepe) | 487.096 (mismos pesos) | Ventana de 1024 muestras a 16 kHz | Estimación de pitch monofónico | MIT | GitHub / PyPI |
| CREPE Full (torchcrepe) | No disponible en la información | Ventana de 1024 muestras a 16 kHz | Estimación de pitch monofónico | MIT | GitHub / PyPI |
| Estimadores tipo pYIN / librosa | No aplica (algoritmo) | Configurable | Estimación de pitch monofónico | Permisiva (ISC en librosa) | PyPI |

AfinIA reutiliza exactamente los pesos de CREPE Tiny, por lo que su precisión de pitch es la de ese modelo; la diferencia frente a CREPE Tiny y CREPE Full es la capa de utilidades de comparación (desviación, ritmo, contorno) y el enfoque en español. Frente a estimadores algorítmicos como pYIN, CREPE Tiny es una red neuronal que suele ofrecer mayor robustez en voz cantada, aunque no se aportan métricas comparativas en la información disponible.

## Limitaciones y advertencias

- La estimación de pitch es monofónica: coros, instrumentos y ruido alteran la lectura y pueden producir valores erróneos.
- Una altura medida no indica por sí sola si alguien canta afinado; hace falta contrastar con la melodía y la referencia tonal del acompañamiento, distinguiendo notas sostenidas, vibrato, deslizamientos y cambios de registro.
- La activación devuelta no es una probabilidad calibrada de afinación correcta.
- Las lecturas de baja activación o escasa energía se marcan como `NaN` y deben filtrarse en producción.
- Esta versión no identifica cantantes ni puntúa automáticamente el parecido tímbrico de una imitación.
- No incluye separación vocal, crítica editorial ni montaje de episodios; esos componentes pertenecen al flujo de producción de AfinIA y quedan fuera del repositorio.
- El modelo no está entrenado ni ajustado específicamente para español: la etiqueta de idioma describe el enfoque del proyecto, no una capacidad multilingüe medida.
- Riesgo de alucinación en sentido estricto no aplica (no es un modelo generativo), pero sí existe riesgo de estimaciones espurias en señales con baja energía o polifonía.
- Licencia MIT permisiva para uso comercial, con la obligación de conservar los avisos de copyright de AfinIA, CREPE y torchcrepe incluidos en `LICENSE` y `LICENSE-CREPE`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/luiscandela19/AfinIA
- CREPE (repositorio): https://github.com/marl/crepe
- Artículo CREPE: https://arxiv.org/abs/1802.06182
- torchcrepe (repositorio): https://github.com/maxrmorrison/torchcrepe/tree/19e2ec3d494c0797a5ff2a11408ec5838fba6681
- Pesos Tiny originales de torchcrepe: https://github.com/maxrmorrison/torchcrepe/blob/19e2ec3d494c0797a5ff2a11408ec5838fba6681/torchcrepe/assets/tiny.pth
