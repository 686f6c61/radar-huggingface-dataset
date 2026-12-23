# Kai9987kai/SONAPSE-SUPERMIX-REBOUND

## Resumen

SONAPSE-SUPERMIX-REBOUND es un paquete de investigación de robótica y simulación publicado por Kai9987kai (investigador principal: Kai William Piper) en Hugging Face. No es un modelo de lenguaje grande, sino un controlador de observación para un entorno de laberinto de 60 movimientos: un agente tipo courier percibe un parche de sensor de 5 × 5, recuerda su comando anterior y una bandera de recogida, debe recoger cinco cristales y dispone de un único movimiento de recuperación, incluso si el cambio choca contra una pared.

El paquete incluye un guardián WebAssembly de 4.075 bytes, evidencia de simulación emparejada y un laboratorio offline en HTML para enseñanza y auditoría. La contribución técnica es una regla de sustitución única (32 bytes) que extiende reglas previas de repetición y ciclos alternos: tras cuatro recogidas observadas, si el quinto objeto está fuera de vista y una intersección conocida tiene una propuesta ya intentada, el guardián puede elegir una salida aparente distinta. No se añaden pesos nuevos ajustados.

El resultado es deliberadamente modesto y reproducible: la búsqueda tardía mejora en +2 y +9 misiones sobre 8.192 misiones estructuradas, frente a una ganancia requerida de 82, y el mapeador original sigue siendo la referencia. Es relevante ahora como caso de estudio de reproducibilidad, evaluación pareada de decisiones y auditoría de intervenciones únicas en robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador de observación con guardián WebAssembly (4.075 bytes); no es un transformer |
| Parametros totales | No disponible (el guardián ocupa 4.075 bytes; no se declaran parámetros de red neuronal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entorno de 60 movimientos; ventana de observación de 5 × 5) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible ("No new blanket license applies") |
| Formato de pesos | WebAssembly (guard.wasm), HTML offline, ZIP de estudios, CSV/GZ de informes |

## Arquitectura y entrenamiento

El componente central es un guardián WebAssembly de 4.075 bytes que consume observaciones y una propuesta de acción existente; necesita un controlador base para navegar. Implementa tres reglas que comparten una única sustitución: repetición, ciclos alternos y una regla tardía que se activa tras cuatro recogidas observadas cuando el quinto objeto está fuera de vista y una intersección conocida tiene una propuesta previamente intentada. El guardián no incorpora nuevos pesos ajustados.

El entrenamiento no se describe en términos de tokens ni de dataset de texto. La evidencia procede de misiones estructuradas en simulación: paneles de 8.192 misiones para confirmación y repetición interna, paneles de 4.096 para misiones saludables y 440 comparaciones registradas. El archivo incluye los pequeños coeficientes del selector del estudio anterior, pero excluye el build en vivo y los checkpoints upstream. La re-ejecución de las políticas requiere la implementación externa fijada PARALLAX y sus pesos originales. La repetición se realizó de forma interna en un portátil CPU con Windows ARM64, sin replicación externa ni prueba con robot real.

## Capacidades

- Navegación en laberinto de 60 movimientos con percepción de parche de sensor de 5 × 5.
- Manejo de lecturas de pared potencialmente erróneas (ruido en la observación).
- Recogida de cinco cristales con bandera de pickup.
- Uso de un único movimiento de recuperación, incluso si el cambio choca contra una pared.
- Guardián de sustitución de acciones que consume observaciones y una propuesta de acción existente.
- Evaluación pareada de decisiones y auditoría de intervenciones únicas.
- Ejecución portable en WebAssembly y en Node (67.710 entradas de guardián probadas).
- Laboratorio offline en HTML con 821 ejemplos, enriquecido con casos difíciles.
- Verificación de integridad mediante SHA-256 y scripts de reproducción en Python 3.12 y NumPy 2.3.5.
- No se declaran capacidades de generación de texto, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Auditoría de decisiones pareadas en robótica simulada: el paquete permite comparar, turno a turno, la propuesta del mapeador base frente a la sustitución del guardián usando los CSV de comparaciones y turnos emparejados, lo que facilita detectar si una mejora aparente proviene de la regla o del azar.
- Enseñanza de reproducibilidad en investigación: el laboratorio offline en HTML con 821 ejemplos y las confirmaciones 5201 y 2897 permiten mostrar en clase cómo una única intervención rescata una misión y otra choca contra una pared.
- Investigación en simulación de navegación con sensores ruidosos: el entorno de 5 × 5 con lecturas de pared erróneas sirve como banco de pruebas para controladores de observación parcial y movimiento de recuperación único.
- Integración de guardianes portables en pipelines de evaluación: el guard.wasm de 4.075 bytes puede incrustarse en un simulador o en un entorno Node para filtrar propuestas de acción sin dependencias npm ni pesos de modelo.
- Verificación de integridad de artefactos científicos: los checksums SHA-256 y los scripts `late/verify.py` y `late/native/test_portable.mjs` permiten validar que los resultados publicados se reproducen byte a byte.
- Estudio de casos de fracaso en robótica: los informes de misiones saludables (caída de 3 y 4 victorias en paneles de 4.096) documentan cómo una regla aparentemente beneficiosa puede degradar el rendimiento base, útil para diseñar protocolos de regresión.

## Benchmarks y rendimiento

| Misiones estructuradas | Reglas previas | Búsqueda tardía | Cambio neto | Ganancia requerida |
|---|---:|---:|---:|---:|
| Confirmación, 8.192 | 5.817 | 5.819 | +2 | 82 |
| Repetición interna, 8.192 | 5.869 | 5.878 | +9 | 82 |

Resultados adicionales declarados en la model card:

| Métrica | Valor |
|---|---|
| Comparaciones requeridas superadas (candidato) | 5 de 14 y 4 de 14 |
| Misiones saludables (paneles de 4.096) | Caída de 3 y 4 victorias frente a reglas previas |
| Ganancia máxima con hindsight (mejor dirección o diferir) | Hasta 7 y 14 victorias primarias |
| Entradas de guardián probadas en Node | 67.710 |
| Ejemplos del laboratorio offline | 821 |

El mapeador original permanece como referencia. Cada victoria primaria extra también se rescató aplicando el mismo cambio al mapeador sin consejo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el guardián WebAssembly ocupa 4.075 bytes y no requiere GPU.
- GPU recomendadas: ninguna; la repetición se ejecutó en un portátil CPU con Windows ARM64.
- Cabe en cualquier equipo consumer: sí, en CPU y en navegador (laboratorio HTML offline).
- Opciones de despliegue: WebAssembly (guard.wasm), Node.js para `late/native/test_portable.mjs`, Python 3.12 con NumPy 2.3.5 para `late/verify.py`, y navegador local para el HTML offline.
- Latencia y throughput: no disponibles. La re-ejecución de las políticas requiere la implementación externa PARALLAX y sus pesos originales.

## Comparativa con modelos similares

No disponible. El paquete no es un modelo de lenguaje ni un checkpoint de red neuronal convencional, y la model card no declara alternativas comparables de la misma categoría. El único punto de comparación interno es el mapeador original (referencia) y las reglas previas de repetición y ciclos alternos, frente a las cuales la búsqueda tardía obtiene +2 y +9 misiones sobre 8.192.

## Limitaciones y advertencias

- No hay replicación externa ni prueba con robot real; la repetición fue interna en un único portátil CPU con Windows ARM64.
- La ganancia neta (+2 y +9 sobre 8.192) queda muy por debajo de la ganancia requerida (82), por lo que la regla tardía no supera el criterio de aceptación.
- El candidato solo superó 5 de 14 y 4 de 14 comparaciones requeridas, y degradó misiones saludables en 3 y 4 victorias en paneles de 4.096.
- El guardián no navega por sí solo: necesita un controlador base y la implementación externa PARALLAX con sus pesos originales para re-ejecutar las políticas.
- La licencia no está disponible; la model card indica que "no new blanket license applies", por lo que el uso comercial debe consultarse con el autor.
- Todas las asignaciones de test están retiradas; los resultados no deben interpretarse como rendimiento en entornos nuevos sin re-evaluación.
- El archivo excluye el build en vivo y los checkpoints upstream, lo que limita la reproducción completa del sistema original.
- El alcance declarado es educativo, de investigación en simulación y de auditoría de decisiones pareadas; no está pensado para despliegue en producción robótica.
- Solo se declara soporte de inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND
- Laboratorio offline (HTML): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/resolve/v1.0.1/dist/REBOUND-Late-Offline.html?download=true
- ZIP de los tres estudios: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/resolve/v1.0.1/dist/SONAPSE-SUPERMIX-REBOUND-LATE.zip?download=true
- ZIP de verificación: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/resolve/v1.0.1/dist/SONAPSE-SUPERMIX-REBOUND-LATE-checks.zip?download=true
- Checksums SHA-256: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.1/dist/SHA256SUMS
- Guardián WebAssembly: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/resolve/v1.0.1/late/native/guard.wasm?download=true
- Guardián standalone y vectores de test: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/resolve/v1.0.1/dist/REBOUND-Guard-v1.0.1.zip?download=true
- Checksum del guardián: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/resolve/v1.0.1/dist/REBOUND-Guard-v1.0.1.zip.sha256?download=true
- Comparaciones (CSV): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.1/late/reports/comparisons.csv
- Turnos tardíos (CSV): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.1/late/reports/late-turns.csv
- Turnos emparejados (CSV): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.1/late/reports/matched-turns.csv
- Totales por unidad (CSV.GZ): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/resolve/v1.0.1/late/reports/units.csv.gz?download=true
- Definiciones de campos: https://github.com/kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.0/late/DATA.md
- API portable: https://github.com/kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.0/late/native/README.md
- Protocolo de experimento: https://github.com/kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.0/late/PROTOCOL.md
- Veredicto: https://github.com/kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.0/late/VERDICT.md
- Instrucciones de reproducción: https://github.com/kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.0/late/REPRODUCE.md
- Release de código fuente: https://github.com/kai9987kai/SONAPSE-SUPERMIX-REBOUND/releases/tag/v1.0.0
- Commit de código fuente: https://github.com/kai9987kai/SONAPSE-SUPERMIX-REBOUND/tree/7a62cf1fb515718aff520c939f989620ce9d6a99
- Avisos de componentes: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.1/NOTICES.md
- Procedencia: https://github.com/kai9987kai/SONAPSE-SUPERMIX-REBOUND/blob/v1.0.0/SOURCES.md
